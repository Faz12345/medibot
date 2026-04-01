from backend.app import create_app
from backend.app.models import User, db

app = create_app('development')

with app.app_context():
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', email='admin@clinic.com')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("✅ Admin created: admin/admin123")
    else:
        print("⚠️ Admin already exists")
