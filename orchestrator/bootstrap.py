import logging
import google.generativeai as genai
from orchestrator.config import get_config

def _setup_logging():
    """Configure python logging with INFO level and clean formatting."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

def bootstrap() -> dict:
    """
    Initializes configuration, prints startup logs, 
    verifies Gemini API connectivity, and returns an initialized services dictionary.
    """
    _setup_logging()
    logger = logging.getLogger("SystemBootstrap")

    logger.info("Starting up system...")
    
    # Initialize Configuration
    try:
        logger.info("Loading configuration...")
        config = get_config()
        logger.info("Configuration loaded and validated successfully.")
    except Exception as e:
        logger.error(f"Failed to load configuration: {e}")
        raise

    # Verify Gemini Connectivity
    logger.info("Testing Gemini API connectivity...")
    try:
        genai.configure(api_key=config.gemini_api_key)
        # Using gemini-3-flash-preview for a fast connectivity test
        model = genai.GenerativeModel("gemini-3-flash-preview")
        response = model.generate_content("Ping. Reply with exactly 'Pong'.")
        
        if response and response.text:
            logger.info("Gemini connectivity verified successfully: AI is responsive.")
        else:
            logger.warning("Warning: Gemini responded but with an empty payload.")
    except Exception as e:
        logger.error(f"Failed to verify Gemini API connectivity: {e}")
        raise

    logger.info("System bootstrap completed successfully.")

    # Return initialized services
    services_dict = {
        "config": config,
    }
    
    return services_dict

if __name__ == "__main__":
    # Allows the code to be runnable independently
    initialized_services = bootstrap()
    print("Services ready:", list(initialized_services.keys()))
