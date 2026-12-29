import hashlib
import os
import sys

# Ensure the script can import the Flask app
sys.path.append(os.getcwd())
from app import app, db, Book, Category, Supplier

# Curated Biology, Artificial Intelligence, and AI Business / Business books
books_data = [
    # --- Biology ---
    {
        "title": "Campbell Biology",
        "author": "Lisa A. Urry, Michael L. Cain",
        "price": 899.00,
        "stock": 20,
        "category": "Biology",
        "supplier": "Pearson",
        "rating": 4.9,
        "reviews_count": 184,
        "description": "Comprehensive foundational biology textbook covering cell biology, genetics, evolution, ecology, and physiology.",
    },
    {
        "title": "Molecular Biology of the Cell",
        "author": "Bruce Alberts",
        "price": 950.00,
        "stock": 15,
        "category": "Biology",
        "supplier": "W. W. Norton & Company",
        "rating": 4.9,
        "reviews_count": 142,
        "description": "Classic reference on cellular organization, molecular genetics, membrane transport, and cell signaling.",
    },
    {
        "title": "The Selfish Gene",
        "author": "Richard Dawkins",
        "price": 420.00,
        "stock": 24,
        "category": "Biology",
        "supplier": "Oxford University Press",
        "rating": 4.8,
        "reviews_count": 210,
        "description": "Landmark work on gene-centered evolutionary biology and natural selection.",
    },
    {
        "title": "Genetics: A Conceptual Approach",
        "author": "Benjamin A. Pierce",
        "price": 760.00,
        "stock": 18,
        "category": "Biology",
        "supplier": "Macmillan Learning",
        "rating": 4.7,
        "reviews_count": 95,
        "description": "Clear, problem-solving guide to classical, molecular, and population genetics.",
    },
    {
        "title": "Lehninger Principles of Biochemistry",
        "author": "David L. Nelson, Michael M. Cox",
        "price": 920.00,
        "stock": 14,
        "category": "Biology",
        "supplier": "Macmillan Learning",
        "rating": 4.9,
        "reviews_count": 163,
        "description": "Authoritative guide to protein structure, enzyme kinetics, bioenergetics, and metabolic pathways.",
    },
    {
        "title": "Human Anatomy & Physiology",
        "author": "Elaine N. Marieb",
        "price": 840.00,
        "stock": 22,
        "category": "Biology",
        "supplier": "Pearson",
        "rating": 4.8,
        "reviews_count": 131,
        "description": "Illustrated textbook exploring human organ systems, homeostasis, and physiological mechanisms.",
    },
    {
        "title": "The Gene: An Intimate History",
        "author": "Siddhartha Mukherjee",
        "price": 499.00,
        "stock": 25,
        "category": "Biology",
        "supplier": "Penguin Random House",
        "rating": 4.8,
        "reviews_count": 198,
        "description": "Narrative history of heredity, DNA discovery, and modern genomic medicine.",
    },
    {
        "title": "Microbiology: An Introduction",
        "author": "Gerard J. Tortora",
        "price": 780.00,
        "stock": 16,
        "category": "Biology",
        "supplier": "Pearson",
        "rating": 4.7,
        "reviews_count": 88,
        "description": "Essential text on microbial physiology, immunology, infectious diseases, and biotechnology.",
    },

    # --- Artificial Intelligence ---
    {
        "title": "Deep Learning",
        "author": "Ian Goodfellow, Yoshua Bengio, Aaron Courville",
        "price": 880.00,
        "stock": 18,
        "category": "Artificial Intelligence",
        "supplier": "MIT Press",
        "rating": 4.9,
        "reviews_count": 240,
        "description": "Foundational textbook on neural networks, optimization, convolutional networks, and generative models.",
    },
    {
        "title": "Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow",
        "author": "Aurelien Geron",
        "price": 820.00,
        "stock": 25,
        "category": "Artificial Intelligence",
        "supplier": "O'Reilly",
        "rating": 4.9,
        "reviews_count": 312,
        "description": "Practical guide to building end-to-end machine learning and deep learning systems in Python.",
    },
    {
        "title": "Pattern Recognition and Machine Learning",
        "author": "Christopher M. Bishop",
        "price": 890.00,
        "stock": 14,
        "category": "Artificial Intelligence",
        "supplier": "Springer",
        "rating": 4.8,
        "reviews_count": 156,
        "description": "Rigorous introduction to Bayesian inference, graphical models, kernel methods, and probabilistic ML.",
    },
    {
        "title": "Reinforcement Learning: An Introduction",
        "author": "Richard S. Sutton, Andrew G. Barto",
        "price": 790.00,
        "stock": 16,
        "category": "Artificial Intelligence",
        "supplier": "MIT Press",
        "rating": 4.9,
        "reviews_count": 175,
        "description": "Definitive textbook on Markov decision processes, Q-learning, policy gradients, and planning.",
    },
    {
        "title": "Natural Language Processing with Transformers",
        "author": "Lewis Tunstall, Leandro von Werra",
        "price": 740.00,
        "stock": 20,
        "category": "Artificial Intelligence",
        "supplier": "O'Reilly",
        "rating": 4.8,
        "reviews_count": 129,
        "description": "Hands-on guide to fine-tuning and deploying large language and transformer models.",
    },
    {
        "title": "Life 3.0: Being Human in the Age of Artificial Intelligence",
        "author": "Max Tegmark",
        "price": 480.00,
        "stock": 28,
        "category": "Artificial Intelligence",
        "supplier": "Penguin Random House",
        "rating": 4.7,
        "reviews_count": 190,
        "description": "Exploration of how artificial intelligence transforms society, jobs, safety, and the future of life.",
    },
    {
        "title": "AI Engineering: Building Applications with Foundation Models",
        "author": "Chip Huyen",
        "price": 860.00,
        "stock": 22,
        "category": "Artificial Intelligence",
        "supplier": "O'Reilly",
        "rating": 4.9,
        "reviews_count": 115,
        "description": "Production blueprint for prompt engineering, RAG, evaluation, agents, and LLM optimization.",
    },
    {
        "title": "Generative Deep Learning",
        "author": "David Foster",
        "price": 750.00,
        "stock": 19,
        "category": "Artificial Intelligence",
        "supplier": "O'Reilly",
        "rating": 4.8,
        "reviews_count": 108,
        "description": "Comprehensive walkthrough of VAEs, GANs, diffusion models, and autoregressive transformers.",
    },

    # --- Business & AI in Business ---
    {
        "title": "Prediction Machines: The Simple Economics of Artificial Intelligence",
        "author": "Ajay Agrawal, Joshua Gans, Avi Goldfarb",
        "price": 590.00,
        "stock": 22,
        "category": "Business",
        "supplier": "Harvard Business Review Press",
        "rating": 4.8,
        "reviews_count": 164,
        "description": "Strategic business guide showing how cheaper AI prediction reshapes decision-making and company strategy.",
    },
    {
        "title": "Competing in the Age of AI: Strategy and Leadership",
        "author": "Marco Iansiti, Karim R. Lakhani",
        "price": 640.00,
        "stock": 20,
        "category": "Business",
        "supplier": "Harvard Business Review Press",
        "rating": 4.8,
        "reviews_count": 148,
        "description": "How AI-driven operating models replace traditional firms and scale digital networks.",
    },
    {
        "title": "Power and Prediction: The Disruptive Economics of Artificial Intelligence",
        "author": "Ajay Agrawal, Joshua Gans, Avi Goldfarb",
        "price": 620.00,
        "stock": 18,
        "category": "Business",
        "supplier": "Harvard Business Review Press",
        "rating": 4.7,
        "reviews_count": 92,
        "description": "Business playbook for redesigning entire workflows and systems around AI capabilities.",
    },
    {
        "title": "The AI-First Company: How to Compete and Win with AI",
        "author": "Ash Fontana",
        "price": 560.00,
        "stock": 21,
        "category": "Business",
        "supplier": "Penguin Random House",
        "rating": 4.7,
        "reviews_count": 87,
        "description": "Actionable framework for building data flywheels, hiring AI talent, and scaling enterprise ROI.",
    },
    {
        "title": "Human + Machine: Reimagining Work in the Age of AI",
        "author": "Paul R. Daugherty, H. James Wilson",
        "price": 580.00,
        "stock": 17,
        "category": "Business",
        "supplier": "Harvard Business Review Press",
        "rating": 4.6,
        "reviews_count": 112,
        "description": "Enterprise case studies demonstrating how human teams and intelligent systems collaborate.",
    },
    {
        "title": "Co-Intelligence: Living and Working with AI",
        "author": "Ethan Mollick",
        "price": 520.00,
        "stock": 24,
        "category": "Business",
        "supplier": "Penguin Random House",
        "rating": 4.8,
        "reviews_count": 176,
        "description": "Practical business and leadership insights on partnering with generative AI every day.",
    },
    {
        "title": "The Lean Startup",
        "author": "Eric Ries",
        "price": 450.00,
        "stock": 30,
        "category": "Business",
        "supplier": "Penguin Random House",
        "rating": 4.8,
        "reviews_count": 320,
        "description": "Proven methodology for rapid validated learning, MVP experimentation, and product-market fit.",
    },
    {
        "title": "Zero to One: Notes on Startups, or How to Build the Future",
        "author": "Peter Thiel, Blake Masters",
        "price": 430.00,
        "stock": 26,
        "category": "Business",
        "supplier": "Penguin Random House",
        "rating": 4.8,
        "reviews_count": 295,
        "description": "Essential entrepreneurship guide to building original technology businesses and durable value.",
    },
]


def get_or_create_category(name):
    cat = Category.query.filter_by(name=name).first()
    if not cat:
        cat = Category(name=name)
        db.session.add(cat)
        db.session.commit()
    return cat


def get_or_create_supplier(name):
    sup = Supplier.query.filter_by(name=name).first()
    if not sup:
        sup = Supplier(name=name)
        db.session.add(sup)
        db.session.commit()
    return sup


def make_cover_url(title, author):
    seed = hashlib.sha256(f"{title}{author}".encode()).hexdigest()[:10]
    return f"https://picsum.photos/seed/{seed}/400/600"


with app.app_context():
    db.create_all()
    added_count = 0
    for b in books_data:
        cat = get_or_create_category(b["category"])
        sup = get_or_create_supplier(b["supplier"])
        existing = Book.query.filter_by(title=b["title"]).first()
        if existing:
            print(f"Skipping existing book: {b['title']}")
            continue

        book = Book(
            title=b["title"],
            author=b["author"],
            price=b["price"],
            stock=b["stock"],
            min_stock_alert=5,
            rating=b.get("rating", 4.8),
            reviews_count=b.get("reviews_count", 50),
            category_id=cat.id,
            supplier_id=sup.id,
            description=b["description"],
            image_url=make_cover_url(b["title"], b["author"]),
        )
        db.session.add(book)
        added_count += 1
        print(f"Added [{b['category']}]: {b['title']}")

    db.session.commit()
    print(f"\nInserted {added_count} new books.")
    for cname in ("Biology", "Artificial Intelligence", "Business"):
        cnt = Book.query.join(Category).filter(Category.name == cname).count()
        print(f"Category '{cname}': {cnt} book(s)")
    print(f"Total Books in DB: {Book.query.count()}")
