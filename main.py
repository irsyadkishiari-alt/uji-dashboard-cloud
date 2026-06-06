from flask import Flask, render_template_string
import os

app = Flask(__name__)

# Halaman Dashboard Admin Sederhana
@app.route('/')
def dashboard():
    # Simulasi data yang ditarik dari database cloud
    admin_name = "Anin"
    role = "Super Admin"
    status_server = "ONLINE DI CLOUD"
    
    html_template = """
    <html>
        <head><title>Dashboard Admin</title></head>
        <body style="font-family: Arial; margin: 40px; background: #f4f6f9;">
            <div style="background: white; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                <h2> Dashboard Admin Toko</h2>
                <hr>
                <p><strong>Selamat Datang,</strong> {{ name }}!</p>
                <p><strong>Role:</strong> {{ role }}</p>
                <p style="color: green;"><strong>Status Sistem:</strong> {{ status }}</p>
            </div>
        </body>
    </html>
    """
    return render_template_string(html_template, name=admin_name, role=role, status=status_server)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
