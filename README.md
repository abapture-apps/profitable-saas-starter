# SaaS Starter - Profitable SaaS Application

A complete, production-ready SaaS starter application built with Python Flask, featuring user authentication, Stripe payment integration, and Docker support.

## Features

- **User Authentication**: Secure registration and login system with password hashing
- **Stripe Integration**: Complete checkout flow with subscription management
- **Responsive UI**: Modern, mobile-friendly landing page and dashboard
- **Docker Support**: Easy deployment with Docker and docker-compose
- **Database**: SQLAlchemy ORM with SQLite (easily upgradable to PostgreSQL)
- **Session Management**: Secure user sessions with Flask-Login
- **Form Validation**: Built-in form validation with WTForms
- **Flash Messages**: User feedback for all actions
- **Webhook Support**: Handle Stripe subscription events

## Project Structure

```
profitable-saas-starter/
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── models.py              # Database models
├── forms.py               # WTForms definitions
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.yml     # Docker Compose configuration
├── .env.example           # Environment variables template
├── .gitignore            # Git ignore rules
└── templates/            # HTML templates
    ├── base.html         # Base template
    ├── index.html        # Landing page
    ├── register.html     # Registration page
    ├── login.html        # Login page
    ├── dashboard.html    # User dashboard
    └── pricing.html      # Pricing/checkout page
```

## Prerequisites

- Python 3.11 or higher
- Docker and Docker Compose (for containerized deployment)
- Stripe account with API keys

## Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd profitable-saas-starter
```

### 2. Set Up Environment Variables

Copy the example environment file and configure your settings:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here-change-in-production
DATABASE_URL=sqlite:///saas.db
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key_here
STRIPE_PUBLISHABLE_KEY=pk_test_your_stripe_publishable_key_here
STRIPE_PRODUCT_ID=prod_TVfeyolb3KRwBP
STRIPE_PRICE_ID=price_1SYeJ915KrVrjC43KOwudTzX
```

**Important**:
- Replace `STRIPE_SECRET_KEY` with your actual Stripe secret key
- Replace `STRIPE_PUBLISHABLE_KEY` with your actual Stripe publishable key
- The Product ID and Price ID are pre-configured but can be changed

### 3. Running Locally (Without Docker)

#### Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

#### Initialize Database

```bash
python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

#### Run the Application

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

### 4. Running with Docker

#### Build and Run

```bash
# Build and start the container
docker-compose up --build

# Or run in detached mode
docker-compose up -d --build
```

Visit `http://localhost:5000` in your browser.

#### Stop the Container

```bash
docker-compose down
```

## Configuration

### Stripe Setup

1. **Create a Stripe Account**: Sign up at [stripe.com](https://stripe.com)

2. **Get API Keys**:
   - Go to Dashboard → Developers → API keys
   - Copy your Publishable key and Secret key
   - Add them to your `.env` file

3. **Create Product and Price**:
   - Go to Dashboard → Products
   - Create a new product or use existing Product ID: `prod_TVfeyolb3KRwBP`
   - Set up pricing or use existing Price ID: `price_1SYeJ915KrVrjC43KOwudTzX`

4. **Configure Webhooks** (for production):
   - Go to Dashboard → Developers → Webhooks
   - Add endpoint: `https://your-domain.com/webhook`
   - Select events: `customer.subscription.updated`, `customer.subscription.deleted`
   - Copy webhook signing secret to `.env` as `STRIPE_WEBHOOK_SECRET`

### Database Configuration

By default, the application uses SQLite. For production, you can switch to PostgreSQL:

1. Install PostgreSQL driver:
   ```bash
   pip install psycopg2-binary
   ```

2. Update `DATABASE_URL` in `.env`:
   ```env
   DATABASE_URL=postgresql://username:password@localhost/dbname
   ```

## Usage

### User Flow

1. **Landing Page** (`/`): Marketing page with features and call-to-action
2. **Registration** (`/register`): New users create an account
3. **Login** (`/login`): Existing users sign in
4. **Dashboard** (`/dashboard`): View account and subscription status
5. **Pricing** (`/pricing`): View plans and subscribe
6. **Checkout**: Stripe-hosted checkout flow
7. **Success**: Return to dashboard with active subscription

### API Endpoints

- `GET /` - Landing page
- `GET/POST /register` - User registration
- `GET/POST /login` - User login
- `GET /logout` - User logout
- `GET /dashboard` - User dashboard (protected)
- `GET /pricing` - Pricing page
- `POST /create-checkout-session` - Create Stripe checkout (protected)
- `GET /checkout/success` - Checkout success callback (protected)
- `GET /checkout/cancel` - Checkout cancelled callback (protected)
- `POST /webhook` - Stripe webhook handler
- `POST /cancel-subscription` - Cancel subscription (protected)

## Development

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-flask

# Run tests (when test suite is added)
pytest
```

### Database Migrations

To reset the database during development:

```bash
# Delete the database file
rm saas.db

# Reinitialize
python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

## Deployment

### Heroku

1. Create a new Heroku app:
   ```bash
   heroku create your-app-name
   ```

2. Set environment variables:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set STRIPE_SECRET_KEY=your-stripe-secret-key
   heroku config:set STRIPE_PUBLISHABLE_KEY=your-stripe-publishable-key
   ```

3. Deploy:
   ```bash
   git push heroku main
   ```

### DigitalOcean/AWS/GCP

1. Build Docker image:
   ```bash
   docker build -t saas-starter .
   ```

2. Push to container registry

3. Deploy using your platform's container service

4. Set environment variables in your platform's dashboard

## Security Considerations

- Change `SECRET_KEY` in production
- Use HTTPS in production
- Enable Stripe webhook signature verification
- Set `FLASK_ENV=production` in production
- Use a robust database (PostgreSQL) in production
- Implement rate limiting for API endpoints
- Add CSRF protection (included via Flask-WTF)
- Regular security updates for dependencies

## Customization

### Changing Pricing

1. Update Stripe Product/Price IDs in `.env`
2. Update pricing display in `templates/pricing.html`

### Adding Features

1. Add routes in `app.py`
2. Create templates in `templates/`
3. Add database models in `models.py`
4. Create forms in `forms.py`

### Styling

All styles are embedded in templates. Consider extracting to:
- Static CSS files in `static/css/`
- CSS framework like Tailwind or Bootstrap

## Troubleshooting

### Issue: "No such table: user"
**Solution**: Initialize the database:
```bash
python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

### Issue: Stripe checkout not working
**Solution**:
- Verify API keys are correct in `.env`
- Check browser console for JavaScript errors
- Ensure you're using test mode keys for development

### Issue: Database locked
**Solution**: SQLite has limited concurrency. For production, use PostgreSQL.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - feel free to use this for your own projects!

## Support

For issues and questions:
- Create an issue in the repository
- Check Stripe documentation: https://stripe.com/docs
- Flask documentation: https://flask.palletsprojects.com/

## Roadmap

- [ ] Email verification
- [ ] Password reset functionality
- [ ] Email notifications
- [ ] Multiple subscription tiers
- [ ] Usage-based billing
- [ ] Admin panel
- [ ] API endpoints for mobile apps
- [ ] Two-factor authentication

## Credits

Built with:
- [Flask](https://flask.palletsprojects.com/) - Web framework
- [Stripe](https://stripe.com) - Payment processing
- [SQLAlchemy](https://www.sqlalchemy.org/) - Database ORM
- [Flask-Login](https://flask-login.readthedocs.io/) - User session management
- [WTForms](https://wtforms.readthedocs.io/) - Form handling

---

**Ready to build your profitable SaaS?** Start customizing and ship your product! 🚀