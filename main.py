import sys
import threading
import webview
from app import create_app
from app.utils.resource_path import get_resource_path

def start_flask(app):
    """Run Flask in a background thread — never call app.run() on main thread with PyWebView"""
    app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)

if __name__ == '__main__':
    app = create_app()

    # Start Flask server in daemon thread
    flask_thread = threading.Thread(target=start_flask, args=(app,), daemon=True)
    flask_thread.start()

    # Open PyWebView window — this blocks until window is closed
    webview.create_window(
        title='School Management System',
        url='http://127.0.0.1:5000',
        width=1366,
        height=768,
        min_size=(1024, 600),
        resizable=True
    )
    webview.start()
