# PowerShell script to create Event Hub matching Kafka topic name
# This ensures the Event Hub exists before deploying MM2 connector

param(
    [string]$ResourceGroup = "RWG-ML-POC",
    [string]$Namespace = "rwg-ml-poc",
    [string]$TopicName = "tos.SparcsN4_T2.dbo.ref_bizunit_master",
    [int]$PartitionCount = 2,
    [int]$MessageRetention = 1
)

Write-Host "Creating Event Hub for topic: $TopicName" -ForegroundColor Green
Write-Host "=========================================="
Write-Host ""

# Check if Event Hub already exists
Write-Host "Checking if Event Hub already exists..."
try {
    $existing = az eventhubs eventhub show `
        --resource-group $ResourceGroup `
        --namespace-name $Namespace `
        --name $TopicName `
        2>&1 | ConvertFrom-Json
    
    Write-Host "✓ Event Hub '$TopicName' already exists" -ForegroundColor Green
    $existing | ConvertTo-Json -Depth 10
} catch {
    # Event Hub doesn't exist, create it
    Write-Host "Creating Event Hub..."
    try {
        az eventhubs eventhub create `
            --resource-group $ResourceGroup `
            --namespace-name $Namespace `
            --name $TopicName `
            --partition-count $PartitionCount `
            --message-retention $MessageRetention
        
        Write-Host "✓ Event Hub created successfully!" -ForegroundColor Green
    } catch {
        Write-Host "Error creating Event Hub:" -ForegroundColor Red
        $_.Exception.Message
        exit 1
    }
}

# Get connection string
Write-Host ""
Write-Host "Getting connection string..."
try {
    $connectionString = az eventhubs namespace authorization-rule keys list `
        --resource-group $ResourceGroup `
        --namespace-name $Namespace `
        --name RootManageSharedAccessKey `
        --query primaryConnectionString `
        --output tsv
    
    Write-Host ""
    Write-Host "Connection String:" -ForegroundColor Yellow
    Write-Host $connectionString
    Write-Host ""
    Write-Host "Add this to your MM2 connector configuration as <EVENTHUB_CONNECTION_STRING>" -ForegroundColor Cyan
} catch {
    Write-Host "Error retrieving connection string:" -ForegroundColor Red
    $_.Exception.Message
}

