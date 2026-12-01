import logging
import time
import random
import uuid
import sys

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Realistic Data Pools
FIRST_NAMES = ["James", "Mary", "Robert", "Patricia", "John", "Jennifer", "Michael", "Linda"]
LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis"]
DOMAINS = ["gmail.com", "outlook.com", "company.internal", "startup.io"]
SERVICES = ["frontend-ui", "backend-api", "auth-service", "payment-gateway"]
ENDPOINTS = ["/login", "/api/v1/user", "/api/v2/payment", "/logout", "/health"]

def get_random_pii():
    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)
    email = f"{first.lower()}.{last.lower()}@{random.choice(DOMAINS)}"
    return f"{first} {last}", email

def generate_logs():
    while True:
        service_name = random.choice(SERVICES)
        logger = logging.getLogger(service_name)
        
        name, email = get_random_pii()
        ip = f"10.0.{random.randint(0, 255)}.{random.randint(1, 254)}"
        session_id = uuid.uuid4().hex
        
        event_type = random.random()
        
        if event_type < 0.4: # API Request
            endpoint = random.choice(ENDPOINTS)
            logger.info(f"User {name} ({email}) requested {endpoint} from IP {ip}")
        
        elif event_type < 0.6: # Authentication
            if random.random() > 0.1:
                logger.info(f"Login successful for {email}. Session: {session_id}")
            else:
                logger.warning(f"Failed login attempt for {email} from IP {ip}")
        
        elif event_type < 0.8: # Database/Backend
            db_id = random.randint(1, 5)
            db_url = f"postgresql://app_user:s3cr3t_p4ss@db-cluster-{db_id}.internal:5432/app_db"
            if random.random() > 0.05:
                logger.info(f"Query executed on {db_url} for user {name}")
            else:
                logger.error(f"Database connection timeout on {db_url} while serving {email}")
        
        else: # External API / Payment
            api_key = f"sk_live_{uuid.uuid4().hex[:20]}"
            if random.random() > 0.1:
                logger.info(f"Payment processed successfully for {name} using key {api_key}")
            else:
                logger.error(f"Payment failed for {email}. Provider returned error 500. API_KEY: {api_key}")

        time.sleep(random.uniform(0.5, 2.0))

if __name__ == "__main__":
    logging.info("Starting Multi-Service Log Generation Simulator...")
    try:
        generate_logs()
    except KeyboardInterrupt:
        logging.info("Shutting down simulator.")
        sys.exit(0)
