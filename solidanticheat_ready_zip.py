import zipfile
import os

# Maak een map voor de bestanden
temp_dir = '/mnt/data/SolidAntiCheat_final'
os.makedirs(temp_dir, exist_ok=True)

# Bestanden en inhoud
files = {
    'index.html': """<!DOCTYPE html>
<html lang='nl'>
<head>
<meta charset='UTF-8'>
<meta name='viewport' content='width=device-width, initial-scale=1.0'>
<title>SolidAntiCheat</title>
<link rel='stylesheet' href='style.css'>
</head>
<body>
<header>
<h1>SolidAntiCheat</h1>
<nav>
<a href='index.html'>Home</a>
<a href='dashboard.html'>Dashboard</a>
</nav>
</header>
<main>
<section class='intro'>
<h2>Welkom bij SolidAntiCheat</h2>
<p>Het ultieme anticheat-systeem voor jouw FiveM server.</p>
</section>
<section class='server-status'>
<h2>Server Status</h2>
<p id='status'>Laden...</p>
<p id='players'>Spelers: --</p>
</section>
</main>
<footer>
<p>&copy; 2026 SolidAntiCheat | Contact via Discord</p>
</footer>
<script src='script.js'></script>
</body>
</html>""",

    'dashboard.html': """<!DOCTYPE html>
<html lang='nl'>
<head>
<meta charset='UTF-8'>
<meta name='viewport' content='width=device-width, initial-scale=1.0'>
<title>SolidAntiCheat Dashboard</title>
<link rel='stylesheet' href='style.css'>
</head>
<body>
<header>
<h1>SolidAntiCheat Dashboard</h1>
<nav>
<a href='index.html'>Home</a>
</nav>
</header>
<main>
<section>
<h2>Laatste logs</h2>
<table id='logsTable'>
<tr><th>Tijd</th><th>Speler</th><th>Actie</th></tr>
</table>
</section>
</main>
<footer>
<p>&copy; 2026 SolidAntiCheat | Alleen voor staff</p>
</footer>
<script src='script.js'></script>
</body>
</html>""",

    'style.css': """body { font-family: 'Segoe UI', sans-serif; margin:0; background-color:#e6f0ff; color:#ffffff; }
header { background-color:#0047b3; padding:1rem; display:flex; justify-content:space-between; align-items:center; }
header h1 { color:#ffffff; }
nav a { color:#ffffff; margin-left:1rem; text-decoration:none; font-weight:bold; }
nav a:hover { color:#99ccff; }
main { padding:2rem; }
section { margin-bottom:2rem; }
.server-status { background-color:#3399ff; padding:1rem; border-radius:10px; color:#ffffff; box-shadow:0 4px 10px rgba(0,0,0,0.2); }
.intro { background-color:#0073e6; padding:1rem; border-radius:10px; margin-bottom:2rem; }
footer { text-align:center; padding:1rem; background-color:#0047b3; position:fixed; width:100%; bottom:0; color:#ffffff; }
table { width:100%; border-collapse:collapse; margin-top:1rem; }
th, td { padding:10px; text-align:left; border-bottom:1px solid #99ccff; }
th { background-color:#0073e6; }
tr:hover { background-color:#3399ff; }""",

    'script.js': """const statusEl = document.getElementById('status');
const playersEl = document.getElementById('players');
function updateServerStatus() {
const online = true;
const players = Math.floor(Math.random() * 50);
if(statusEl) statusEl.textContent = online ? 'Online ✅' : 'Offline ❌';
if(playersEl) playersEl.textContent = 'Spelers: ' + players;
}
updateServerStatus();
setInterval(updateServerStatus, 5000);
const logsTable = document.getElementById('logsTable');
if(logsTable) {
const logs = [
{time:'12:01', player:'Speler1', actie:'Verboden wapen'},
{time:'12:05', player:'Speler2', actie:'Speedhack'},
{time:'12:12', player:'Speler3', actie:'Verboden event'}
];
logs.forEach(log => {
const row = logsTable.insertRow();
row.insertCell(0).textContent = log.time;
row.insertCell(1).textContent = log.player;
row.insertCell(2).textContent = log.actie;
});
}"""
}

# Maak ZIP bestand
zip_path = '/mnt/data/SolidAntiCheat_final.zip'
with zipfile.ZipFile(zip_path, 'w') as zipf:
    for filename, content in files.items():
        file_path = os.path.join(temp_dir, filename)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        zipf.write(file_path, arcname=filename)

zip_path