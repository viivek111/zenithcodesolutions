from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# ══════════════════════════════════════════
#          DATABASE CONFIGURATION
# ══════════════════════════════════════════

app.config['SQLALCHEMY_DATABASE_URI']        = 'sqlite:///zenithcode.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY']                     = 'zenithcode-secret-key-2025'

db = SQLAlchemy(app)


# ══════════════════════════════════════════
#            DATABASE MODELS (TABLES)
# ══════════════════════════════════════════

class Contact(db.Model):
    """Table 1 - Stores contact form submissions"""
    __tablename__ = 'contacts'

    id         = db.Column(db.Integer,     primary_key=True)
    name       = db.Column(db.String(100), nullable=False)
    email      = db.Column(db.String(120), nullable=False)
    service    = db.Column(db.String(100))
    message    = db.Column(db.Text,        nullable=False)
    status     = db.Column(db.String(20),  default='new')   # new / read / replied
    created_at = db.Column(db.DateTime,    default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':         self.id,
            'name':       self.name,
            'email':      self.email,
            'service':    self.service,
            'message':    self.message,
            'status':     self.status,
            'created_at': self.created_at.strftime('%d-%m-%Y %H:%M')
        }

    def __repr__(self):
        return f'<Contact {self.name} | {self.email}>'


class Project(db.Model):
    """Table 2 - Stores portfolio projects"""
    __tablename__ = 'projects'

    id          = db.Column(db.Integer,     primary_key=True)
    title       = db.Column(db.String(200), nullable=False)
    category    = db.Column(db.String(100))
    description = db.Column(db.Text)
    tech_stack  = db.Column(db.String(300))
    image_url   = db.Column(db.String(300))
    live_url    = db.Column(db.String(300))
    featured    = db.Column(db.Boolean,     default=False)
    created_at  = db.Column(db.DateTime,    default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':          self.id,
            'title':       self.title,
            'category':    self.category,
            'description': self.description,
            'tech_stack':  self.tech_stack,
            'live_url':    self.live_url,
            'featured':    self.featured,
            'created_at':  self.created_at.strftime('%d-%m-%Y')
        }

    def __repr__(self):
        return f'<Project {self.title}>'


class Testimonial(db.Model):
    """Table 3 - Stores client testimonials / reviews"""
    __tablename__ = 'testimonials'

    id          = db.Column(db.Integer,     primary_key=True)
    client_name = db.Column(db.String(100), nullable=False)
    client_role = db.Column(db.String(150))
    message     = db.Column(db.Text,        nullable=False)
    rating      = db.Column(db.Integer,     default=5)
    is_visible  = db.Column(db.Boolean,     default=True)
    created_at  = db.Column(db.DateTime,    default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':          self.id,
            'client_name': self.client_name,
            'client_role': self.client_role,
            'message':     self.message,
            'rating':      self.rating,
            'is_visible':  self.is_visible,
            'created_at':  self.created_at.strftime('%d-%m-%Y')
        }

    def __repr__(self):
        return f'<Testimonial {self.client_name} | {self.rating} stars>'


class Subscriber(db.Model):
    """Table 4 - Stores newsletter email subscribers"""
    __tablename__ = 'subscribers'

    id         = db.Column(db.Integer,     primary_key=True)
    email      = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime,    default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':         self.id,
            'email':      self.email,
            'created_at': self.created_at.strftime('%d-%m-%Y %H:%M')
        }

    def __repr__(self):
        return f'<Subscriber {self.email}>'


# ══════════════════════════════════════════
#                  ROUTES
# ══════════════════════════════════════════

# ── HOME PAGE ──
@app.route('/')
def home():
    projects     = Project.query.filter_by(featured=True).limit(4).all()
    testimonials = Testimonial.query.filter_by(is_visible=True).all()
    return render_template('index.html',
                           projects=projects,
                           testimonials=testimonials)


# ── CONTACT FORM ──
@app.route('/api/contact', methods=['POST'])
def contact():
    data    = request.get_json()
    name    = data.get('name',    '').strip()
    email   = data.get('email',   '').strip()
    message = data.get('message', '').strip()
    service = data.get('service', '').strip()

    # Validation
    if not name:
        return jsonify({'success': False, 'message': 'Name is required.'}), 400
    if not email:
        return jsonify({'success': False, 'message': 'Email is required.'}), 400
    if not message:
        return jsonify({'success': False, 'message': 'Message is required.'}), 400

    # Save to database
    new_contact = Contact(
        name    = name,
        email   = email,
        service = service,
        message = message,
        status  = 'new'
    )
    db.session.add(new_contact)
    db.session.commit()

    print(f"[NEW CONTACT] {name} | {email} | Service: {service}")

    return jsonify({
        'success': True,
        'message': f'Thank you {name}! We will contact you within 24 hours.'
    })


# ── VIEW ALL CONTACTS ──
@app.route('/api/contacts')
def get_contacts():
    contacts = Contact.query.order_by(Contact.created_at.desc()).all()
    return jsonify({
        'total':    len(contacts),
        'contacts': [c.to_dict() for c in contacts]
    })


# ── VIEW ALL PROJECTS ──
@app.route('/api/projects')
def get_projects():
    projects = Project.query.order_by(Project.created_at.desc()).all()
    return jsonify({
        'total':    len(projects),
        'projects': [p.to_dict() for p in projects]
    })


# ── VIEW ALL TESTIMONIALS ──
@app.route('/api/testimonials')
def get_testimonials():
    testimonials = Testimonial.query.filter_by(is_visible=True).all()
    return jsonify({
        'total':        len(testimonials),
        'testimonials': [t.to_dict() for t in testimonials]
    })


# ── VIEW ALL SUBSCRIBERS ──
@app.route('/api/subscribers')
def get_subscribers():
    subscribers = Subscriber.query.order_by(Subscriber.created_at.desc()).all()
    return jsonify({
        'total':       len(subscribers),
        'subscribers': [s.to_dict() for s in subscribers]
    })


# ── NEWSLETTER SUBSCRIBE ──
@app.route('/api/subscribe', methods=['POST'])
def subscribe():
    data  = request.get_json()
    email = data.get('email', '').strip()

    if not email:
        return jsonify({'success': False, 'message': 'Email is required.'}), 400

    already_exists = Subscriber.query.filter_by(email=email).first()
    if already_exists:
        return jsonify({'success': False, 'message': 'This email is already subscribed!'}), 400

    new_subscriber = Subscriber(email=email)
    db.session.add(new_subscriber)
    db.session.commit()

    print(f"[NEW SUBSCRIBER] {email}")

    return jsonify({'success': True, 'message': 'Subscribed successfully! Thank you.'})


# ── SITE STATS ──
@app.route('/api/stats')
def stats():
    return jsonify({
        'total_contacts':     Contact.query.count(),
        'total_projects':     Project.query.count(),
        'total_testimonials': Testimonial.query.count(),
        'total_subscribers':  Subscriber.query.count(),
        'new_contacts':       Contact.query.filter_by(status='new').count(),
    })


# ══════════════════════════════════════════
#         SEED DATABASE WITH SAMPLE DATA
# ══════════════════════════════════════════

def seed_database():
    """Adds sample data only if tables are empty"""

    # ── Sample Projects ──
    if Project.query.count() == 0:
        sample_projects = [
            Project(
                title       = 'LuxeShop Platform',
                category    = 'E-Commerce · React',
                description = 'Full-stack e-commerce platform with real-time inventory and AI-powered product recommendations.',
                tech_stack  = 'React, Python, Flask, PostgreSQL, Redis',
                live_url    = 'https://luxeshop.example.com',
                featured    = True
            ),
            Project(
                title       = 'AnalyticsPro Dashboard',
                category    = 'SaaS · Dashboard',
                description = 'Real-time business data visualization platform with custom chart builder.',
                tech_stack  = 'Next.js, Django, Chart.js, Redis',
                live_url    = 'https://analyticspro.example.com',
                featured    = True
            ),
            Project(
                title       = 'HealthTrack App',
                category    = 'Mobile · Flutter',
                description = 'Cross-platform fitness and wellness mobile application with workout tracking.',
                tech_stack  = 'Flutter, Firebase, Python, FastAPI',
                live_url    = 'https://healthtrack.example.com',
                featured    = True
            ),
            Project(
                title       = 'TechCorp Website',
                category    = 'Web · Next.js',
                description = 'Modern corporate website with custom headless CMS and multilingual support.',
                tech_stack  = 'Next.js, Sanity CMS, Tailwind CSS',
                live_url    = 'https://techcorp.example.com',
                featured    = True
            ),
        ]
        db.session.add_all(sample_projects)
        print("  -> Projects table seeded!")

    # ── Sample Testimonials ──
    if Testimonial.query.count() == 0:
        sample_testimonials = [
            Testimonial(
                client_name = 'Rahul Sharma',
                client_role = 'CEO, TechVentures India',
                message     = 'ZenithCode transformed our online presence completely. The website they built increased our conversions by 340% in the first month!',
                rating      = 5
            ),
            Testimonial(
                client_name = 'Priya Patel',
                client_role = 'Founder, StyleBazaar',
                message     = 'The e-commerce platform they built handles thousands of daily transactions flawlessly. Best investment we have ever made.',
                rating      = 5
            ),
            Testimonial(
                client_name = 'Amit Verma',
                client_role = 'Product Manager, FinTech Co.',
                message     = 'Professional, fast, and genuinely caring about results. Delivered our app two weeks ahead of schedule!',
                rating      = 5
            ),
            Testimonial(
                client_name = 'Sneha Gupta',
                client_role = 'Director, EduPlatform',
                message     = 'The UI/UX design work by ZenithCode is world-class. Our user engagement doubled after the redesign.',
                rating      = 5
            ),
        ]
        db.session.add_all(sample_testimonials)
        print("  -> Testimonials table seeded!")

    db.session.commit()
    print("  -> Database seeded successfully!")


# ══════════════════════════════════════════
#                   MAIN
# ══════════════════════════════════════════

if __name__ == '__main__':
    with app.app_context():
        # Create all tables
        db.create_all()
        print("=" * 50)
        print("  DATABASE TABLES CREATED:")
        print("  -> contacts      table OK")
        print("  -> projects      table OK")
        print("  -> testimonials  table OK")
        print("  -> subscribers   table OK")
        print("=" * 50)

        # Add sample data
        seed_database()

        print("=" * 50)
        print("  zenithcode.db is READY!")
        print("  Open: http://localhost:5000")
        print("=" * 50)

    app.run(debug=True, port=5000)
