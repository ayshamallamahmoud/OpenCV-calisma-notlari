try:
    import customtkinter as ctk
    from PIL import Image, ImageTk
except ImportError:
    print("""
    [!] Eksik kütüphane.
        Kurmak için:  pip install customtkinter pillow
    """)
    sys.exit(1)
