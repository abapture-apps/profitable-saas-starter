import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///saas.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Stripe configuration
    STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY')
    STRIPE_PUBLISHABLE_KEY = os.environ.get('STRIPE_PUBLISHABLE_KEY')
    STRIPE_PRODUCT_ID = os.environ.get('STRIPE_PRODUCT_ID', 'prod_TVfeyolb3KRwBP')
    STRIPE_PRICE_ID = os.environ.get('STRIPE_PRICE_ID', 'price_1SYeJ915KrVrjC43KOwudTzX')
