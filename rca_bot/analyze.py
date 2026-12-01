import os
import time
import google.generativeai as genai
from fetch_errors import fetch_error_logs
import yaml
from slack_sdk.webhook import WebhookClient

def load_config():
    with open('rca_bot/config.yaml', 'r') as f:
        return yaml.safe_load(f)

def get_secret(key, config):
    # Try environment variable first, then config file
    return os.environ.get(key) or config.get('secrets', {}).get(key)

def send_slack_notification(message, config):
    webhook_url = get_secret("SLACK_WEBHOOK_URL", config)
    if config['slack']['enabled'] and webhook_url:
        webhook = WebhookClient(webhook_url)
        response = webhook.send(text=f"🚨 *RCA Alert ({config['slack']['channel']})*:\n\n{message}")
        if response.status_code != 200:
            print(f"Error sending Slack notification: {response.body}")
    else:
        print("Slack notification skipped (disabled or missing WEBHOOK_URL)")

def analyze_logs_with_gemini(logs, config):
    if not logs:
        return None

    model = genai.GenerativeModel(
        model_name=config['model'],
        system_instruction=config['system_prompt']
    )
    
    # Take a sample if too many logs
    sample_logs = logs[-20:]
    
    log_text = "\n".join([f"[{l.get('timestamp')}] {l.get('message')}" for l in sample_logs])
    
    user_prompt = config['user_prompt_template'].format(log_text=log_text)
    
    response = model.generate_content(user_prompt)
    return response.text

def monitor_and_analyze(config):
    print("Monitoring service started...")
    while True:
        try:
            print(f"Checking for anomalies (threshold: {config['trigger_threshold']['error_count']} errors)...")
            logs = fetch_error_logs(minutes=config['trigger_threshold']['time_window_minutes'])
            
            if len(logs) >= config['trigger_threshold']['error_count']:
                print(f"ANOMALY DETECTED: {len(logs)} errors found. Triggering RCA...")
                analysis = analyze_logs_with_gemini(logs, config)
                if analysis:
                    print("\n--- RCA Analysis ---\n")
                    print(analysis)
                    print("\n--------------------\n")
                    send_slack_notification(analysis, config)
            else:
                print(f"Healthy: Only {len(logs)} errors found.")
                
        except Exception as e:
            print(f"Error during monitoring loop: {e}")
            
        time.sleep(config['trigger_threshold']['check_interval_seconds'])

if __name__ == "__main__":
    config = load_config()
    
    gemini_key = get_secret("GEMINI_API_KEY", config)
    
    if not gemini_key:
        print("Error: GEMINI_API_KEY not found in environment or config.yaml.")
        exit(1)
        
    genai.configure(api_key=gemini_key)
    monitor_and_analyze(config)
