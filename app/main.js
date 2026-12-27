// Desktop shell: one window, one local address (app://game/), no access to the network or to other files.
const{app,BrowserWindow,protocol,net,session,ipcMain,Menu}=require('electron');
const path=require('path'),{pathToFileURL}=require('url'),ROOT=path.join(__dirname,'game');
protocol.registerSchemesAsPrivileged([{scheme:'app',privileges:{standard:true,secure:true,supportFetchAPI:true}}]);
// saves stay in the folder the first version used
app.setPath('userData',path.join(app.getPath('appData'),'Thambapanni'));
if(!app.requestSingleInstanceLock())app.quit();
app.commandLine.appendSwitch('force_high_performance_gpu');
let win;
app.whenReady().then(()=>{Menu.setApplicationMenu(null);
 protocol.handle('app',req=>{const f=path.normalize(path.join(ROOT,decodeURIComponent(new URL(req.url).pathname)));if(f!==ROOT&&!f.startsWith(ROOT+path.sep))return new Response('',{status:403});return net.fetch(pathToFileURL(f).toString())});
 session.defaultSession.webRequest.onBeforeRequest((d,cb)=>cb({cancel:!/^(app|blob|data|devtools|file):/.test(d.url)}));
 session.defaultSession.setPermissionRequestHandler((_,p,cb)=>cb(p==='fullscreen'));
 win=new BrowserWindow({width:1440,height:860,minWidth:1024,minHeight:640,show:false,backgroundColor:'#10232b',title:'Thambapanni Ages',icon:path.join(__dirname,'icon.png'),webPreferences:{preload:path.join(__dirname,'preload.js'),contextIsolation:true,sandbox:true,nodeIntegration:false}});
 win.once('ready-to-show',()=>{win.maximize();win.show()});win.webContents.setWindowOpenHandler(()=>({action:'deny'}));win.webContents.on('will-navigate',(e,u)=>{if(!u.startsWith('app://game/'))e.preventDefault()});
 win.webContents.on('before-input-event',(e,i)=>{if(i.type==='keyDown'&&i.key==='F11'){win.setFullScreen(!win.isFullScreen());e.preventDefault()}});
 win.loadURL('app://game/index.html')});
app.on('second-instance',()=>{if(win){if(win.isMinimized())win.restore();win.focus()}});
ipcMain.on('quit',()=>app.quit());app.on('window-all-closed',()=>app.quit());
