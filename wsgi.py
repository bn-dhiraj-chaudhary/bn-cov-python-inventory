from app import create_app

app = create_app("development")

if __name__ == "__main__":
    # SEEDED: FLASK_DEBUG - debug=True exposes Werkzeug debugger; binds all interfaces
    app.run(host="0.0.0.0", port=5000, debug=True)
