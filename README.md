.\\venv\\Scripts\\Activate.ps1.\\venv\\Scripts\\Activate.ps1# Medical Avatar System

A sophisticated 3D visualization platform for tracking and analyzing medicine effects on the human body, powered by AI and PostgreSQL.

## ✨ Features

- **3D Avatar Visualization**: Real-time interactive 3D avatar using Three.js
- **Medicine Effects Engine**: Advanced simulation of medicine interactions and effects
- **AI-Powered Analysis**: Medical insights using Google Gemini Pro
- **Secure Database**: Neon PostgreSQL with JSONB support for complex medical data
- **Health Monitoring**: Real-time tracking of patient vitals and conditions
- **Treatment Dashboard**: Comprehensive view of patient treatment plans
- **Medical Reports**: AI-enhanced medical report analysis and visualization
- **Interactive UI**: Responsive web interface with anatomical exploration

## 🛠️ Tech Stack

- **Frontend**: Three.js, JavaScript, HTML5, CSS3
- **Backend**: Python 3.13, Flask
- **Database**: Neon PostgreSQL
- **AI/ML**: Google Gemini Pro, Gemini 2.5 Flash
- **ORM**: SQLAlchemy with psycopg2
- **Security**: SSL-enabled database connections

## 📁 Project Structure

```
medical-avatar-system/
├── app.py                 # Main Flask application
├── models.py              # PostgreSQL database models
├── neon_db_manager.py     # Neon database management
├── avatar_engine_ai.py    # Gemini-powered avatar engine
├── medicine_effects.py    # Medicine simulation engine
├── ai_wrapper.py         # AI model integration
├── api_services.py       # External API integrations
├── database.py          # Database connection handling
├── config.py            # Configuration and settings
├── static/              # Frontend assets
│   ├── css/            # Stylesheets
│   ├── js/             # JavaScript modules
│   │   ├── avatar.js   # 3D avatar controller
│   │   └── three.min.js# Three.js library
│   └── models/         # 3D model assets
└── templates/          # HTML templates
```

## Installation

### Prerequisites

- Python 3.13
- pip (Python package installer)
- PostgreSQL database (Neon)

### Setup

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd medical-avatar-system
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   .\\venv\\Scripts\\Activate.ps1
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file with:
   ```env
   FLASK_ENV=development
   SECRET_KEY=your-secret-key
   DATABASE_URL=postgresql://neondb_owner:your-password@your-neon-host/neondb?sslmode=require&channel_binding=require
   OPENROUTER_API_KEY=your-openrouter-key
   ```

5. **Initialize database**
   ```bash
   python init_db.py
   ```

## 🚀 Running the Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

3. **Development mode**
   For development with debug mode:
   ```bash
   flask run --debug
   ```

## 💡 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**Note**: The system works without API keys, but some features will be limited.

## Installation

### Prerequisites

- Python 3.13
- pip (Python package installer)
- Neon PostgreSQL database

### Setup

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd medical-avatar-system
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   .\\venv\\Scripts\\Activate.ps1
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your Neon database**
   - Create a Neon PostgreSQL database: https://neon.tech
   - Get your database connection URL
   
## Usage

### Running the Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Open your web browser**
   Navigate to: http://localhost:5000

3. **Test the application**
   ```bash
   python test_app.py
   ```

### Using the Application

1. **Dashboard**: View all patients and their basic information
2. **Patient Avatar**: Click on a patient to view their 3D avatar
3. **Medicine Simulation**: Search for medicines and simulate their effects
4. **Health Monitoring**: View real-time health scores and conditions

## API Endpoints

### Core Endpoints
- `GET /` - Dashboard page
- `GET /patient/<id>` - Patient avatar page
- `GET /api/search_medicines` - Search medicines
- `POST /api/simulate_medicine` - Simulate medicine effects
- `POST /api/add_medical_report` - Add medical report
- `GET /api/avatar_state/<id>` - Get avatar state

### Enhanced Endpoints (with API keys)
- `POST /api/analyze_medical_text` - AI text analysis
- `GET /api/get_medicine_details/<name>` - FDA medicine info
- `GET /api/validate_api_keys` - Validate API configuration

## Database Models

### Patient
- Basic patient information (name, age, gender)
- Medical history and reports
- Medicine intake records

### MedicalReport
- Report type (blood test, x-ray, diagnosis, etc.)
- Diagnosis and symptoms
- Severity level
- Date created

### Medicine
- Medicine name and active ingredient
- Description and side effects
- Effectiveness data
- Dosage information

### MedicineIntake
- Patient medicine intake records
- Dosage and timing
- Observed effects

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///medical_avatar.db
```

### Database Configuration

The application uses SQLite by default. To use a different database:

1. Update `app.py`:
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'your-database-url'
   ```

2. Initialize the database:
   ```python
   from app import app, db
   with app.app_context():
       db.create_all()
   ```

## Troubleshooting

### Common Issues

1. **Database Connection**
   - Verify Neon database credentials
   - Check SSL configuration
   - Ensure proper connection string format

2. **Three.js Issues**
   - Check browser console for errors
   - Verify Three.js version compatibility
   - Ensure proper module loading

3. **Import Errors**
   - Ensure virtual environment is activated
   - Install all dependencies: `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Port Issues**
   - Change port in app file: `app.run(port=5001)`
   - Or kill existing process on port 5000

### Testing

Run the test suite:

```bash
python test_app.py
```

## Development

### Adding New Medicines

1. Edit `data/medicines_database.json`
2. Add medicine with effects and side effects
3. Restart the application

### Customizing Avatar

1. Modify `avatar_engine.py` for avatar appearance
2. Update `static/js/avatar.js` for 3D visualization
3. Adjust `static/css/style.css` for styling

### Extending Features

1. Add new routes in `app.py` or `app_simple.py`
2. Create new models in `models.py` (for full version)
3. Update templates in `templates/`

## Dependencies

- **Flask**: Web framework
- **Flask-SQLAlchemy**: Database ORM (full version only)
- **SQLAlchemy**: Database toolkit (full version only)
- **Werkzeug**: WSGI utilities
- **Jinja2**: Template engine
- **python-dotenv**: Environment variable management

## System Features

### Database
- ✅ Neon PostgreSQL with SSL security
- ✅ JSONB support for complex medical data
- ✅ High availability and auto-scaling
- ✅ Native arrays for efficient storage

### AI Integration
- ✅ Google Gemini Pro for analysis
- ✅ Gemini 2.5 Flash for fast responses
- ✅ Advanced medical text processing
- ✅ Real-time insights generation

## License

This project is for educational and demonstration purposes.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

For issues and questions:
1. Check the troubleshooting section
2. Run the appropriate test suite
3. Check browser console for errors
4. Review Flask application logs
5. Use simple version if SQLAlchemy issues occur 