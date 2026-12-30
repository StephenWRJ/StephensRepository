from pywinauto.application import Application

app = Application(backend="uia").start("notepad.exe")
win = app.window(title_re=".*记事本")
win.wait("ready", timeout=10)
doc = win.child_window(control_type="Document")
doc.type_keys("Hello from pywinauto", with_spaces=True)
assert "Hello" in doc.window_text()
app.kill()