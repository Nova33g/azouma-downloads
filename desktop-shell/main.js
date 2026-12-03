const { app, BrowserWindow, Menu, shell } = require("electron");
const path = require("path");
const URL_ = "https://table-order.omommemo0.workers.dev/";
function createWindow() {
  const w = new BrowserWindow({ width: 1280, height: 800, title: "عزومة", icon: path.join(__dirname, "icon.png"), autoHideMenuBar: true, webPreferences: { contextIsolation: true } });
  Menu.setApplicationMenu(null);
  w.loadURL(URL_);
  w.webContents.on("did-fail-load", (e, code, d, u, isMain) => { if (isMain) w.loadFile(path.join(__dirname, "offline.html")); });
  w.webContents.setWindowOpenHandler(({ url }) => { if (url.startsWith(URL_)) return { action: "allow" }; shell.openExternal(url); return { action: "deny" }; });
}
const lock = app.requestSingleInstanceLock();
if (!lock) app.quit(); else app.whenReady().then(createWindow);
app.on("window-all-closed", () => app.quit());
