# Deploy MM2 Connector for ref_bizunit_master topic
# This script creates the Event Hub and deploys the connector

param(
    [string]$ResourceGroup = "RWG-ML-POC",
    [string]$Namespace = "rwg-ml-poc",
    [string]$TopicName = "tos.SparcsN4_T2.dbo.ref_bizunit_master",
    [string]$ConnectUrl = "http://rwg-dev-kafka.avlino.az:8083",
    [string]$ConfigFile = "mm2-connector-config-ref_bizunit.json"
)

Write-Host "Deploying MM2 Connector for: $TopicName" -ForegroundColor Green
Write-Host "=========================================="
Write-Host ""

# Step 1: Create Event Hub
Write-Host "Step 1: Creating Event Hub..." -ForegroundColor Cyan
try {
    $existing = az eventhubs eventhub show `
        --resource-group $ResourceGroup `
        --namespace-name $Namespace `
        --name $TopicName `
        2>&1 | ConvertFrom-Json
    
    Write-Host "✓ Event Hub '$TopicName' already exists" -ForegroundColor Green
} catch {
    Write-Host "Creating Event Hub..."
    az eventhubs eventhub create `
        --resource-group $ResourceGroup `
        --namespace-name $Namespace `
        --name $TopicName `
        --partition-count 2 `
        --message-retention 1
    
    Write-Host "✓ Event Hub created successfully!" -ForegroundColor Green
}

# Step 2: Check if config file exists
Write-Host ""
Write-Host "Step 2: Checking configuration..." -ForegroundColor Cyan
if (-not (Test-Path $ConfigFile)) {
    Write-Host "Error: Configuration file '$ConfigFile' not found!" -ForegroundColor Red
    Write-Host "Please create the configuration file first."
    exit 1
}

# Step 3: Deploy Connector
Write-Host ""
Write-Host "Step 3: Deploying MM2 Connector..." -ForegroundColor Cyan
$config = Get-Content $ConfigFile -Raw | ConvertFrom-Json
$connectorName = $config.name

# Check if connector already exists
try {
    $existing = Invoke-RestMethod -Uri "$ConnectUrl/connectors/$connectorName" -Method Get -ErrorAction Stop
    Write-Host "Connector '$connectorName' already exists." -ForegroundColor Yellow
    $update = Read-Host "Do you want to update it? (y/n)"
    if ($update -eq "y" -or $update -eq "Y") {
        Write-Host "Updating connector..."
        $response = Invoke-RestMethod -Uri "$ConnectUrl/connectors/$connectorName/config" `
            -Method Put `
            -ContentType "application/json" `
            -Body ($config.config | ConvertTo-Json -Depth 10)
        Write-Host "✓ Connector updated successfully!" -ForegroundColor Green
    } else {
        Write-Host "Deployment cancelled."
        exit 0
    }
} catch {
    # Connector doesn't exist, create new one
    Write-Host "Deploying new connector..."
    try {
        $response = Invoke-RestMethod -Uri "$ConnectUrl/connectors" `
            -Method Post `
            -ContentType "application/json" `
            -Body ($config | ConvertTo-Json -Depth 10)
        Write-Host "✓ Connector deployed successfully!" -ForegroundColor Green
    } catch {
        Write-Host "Error deploying connector:" -ForegroundColor Red
        if ($_.ErrorDetails.Message) {
            Write-Host $_.ErrorDetails.Message
        } else {
            Write-Host $_.Exception.Message
        }
        exit 1
    }
}

# Step 4: Verify Status
Write-Host ""
Write-Host "Step 4: Verifying connector status..." -ForegroundColor Cyan
Start-Sleep -Seconds 3

try {
    $status = Invoke-RestMethod -Uri "$ConnectUrl/connectors/$connectorName/status" -Method Get
    Write-Host ""
    Write-Host "Connector Status:" -ForegroundColor Yellow
    $status | ConvertTo-Json -Depth 10
    
    if ($status.connector.state -eq "RUNNING") {
        Write-Host ""
        Write-Host "✓ Connector is RUNNING" -ForegroundColor Green
    } else {
        Write-Host ""
        Write-Host "⚠ Connector state: $($status.connector.state)" -ForegroundColor Yellow
        if ($status.connector.state -eq "FAILED") {
            Write-Host "Error: $($status.connector.trace)" -ForegroundColor Red
        }
    }
} catch {
    Write-Host "Error checking connector status:" -ForegroundColor Red
    $_.Exception.Message
}

Write-Host ""
Write-Host "Deployment complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "  1. Check Azure Portal → Event Hubs → Metrics for incoming messages"
Write-Host "  2. Monitor connector status: Invoke-RestMethod -Uri '$ConnectUrl/connectors/$connectorName/status' | ConvertTo-Json"
Write-Host "  3. View connector in akHQ.IO: Connects → kafka-connect-1 → $connectorName"

