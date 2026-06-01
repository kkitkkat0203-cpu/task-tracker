# Setup script for Task Tracker CLI

$mysqlBin = "C:\Program Files\MySQL\MySQL Server 8.4\bin\mysql.exe"
$pythonPip = "pip"

Write-Host "Installing Python dependencies..."
& $pythonPip install -r requirements.txt

Write-Host "Setting up MySQL database and table..."
$sql = @"
CREATE DATABASE IF NOT EXISTS task_tracker;
USE task_tracker;
CREATE TABLE IF NOT EXISTS tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    status ENUM('pending', 'done') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"@

$dbPassword = $env:DB_PASSWORD
if (-not $dbPassword) { $dbPassword = Read-Host "Enter MySQL root password" -AsSecureString | ConvertFrom-SecureString -AsPlainText }
$sql | & $mysqlBin -u root -p"$dbPassword"

Write-Host "Done! Run the app with:"
Write-Host "  python task_tracker.py add `"Your task here`""
Write-Host "  python task_tracker.py list"
Write-Host "  python task_tracker.py complete <id>"
Write-Host "  python task_tracker.py delete <id>"
