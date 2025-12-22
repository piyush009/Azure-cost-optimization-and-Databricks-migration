# Security Notes

## ⚠️ Important Security Warning

The MM2 connector configuration files contain **sensitive connection strings with shared access keys**. 

### Current Security Status

**Connection String Exposed:**
- The connection string with the shared access key is visible in the configuration files
- This key provides full access to your Event Hubs namespace

### Security Best Practices

#### 1. **Never Commit Secrets to Git**
- ✅ Configuration files with secrets are in `.gitignore`
- ⚠️ **DO NOT** commit files containing actual connection strings
- Use template files (`*-template.json`) for version control

#### 2. **Rotate Keys Regularly**
If this key has been exposed:
```powershell
# Generate new key
az eventhubs namespace authorization-rule keys renew `
  --resource-group RWG-ML-POC `
  --namespace-name rwg-ml-poc `
  --name RootManageSharedAccessKey `
  --key PrimaryKey
```

#### 3. **Use Azure Key Vault (Recommended for Production)**

Store connection strings in Azure Key Vault:

```powershell
# Store connection string in Key Vault
az keyvault secret set `
  --vault-name your-keyvault-name `
  --name eventhub-connection-string `
  --value "Endpoint=sb://rwg-ml-poc.servicebus.windows.net/;..."
```

Then reference in your configuration:
```json
{
  "target.sasl.jaas.config": "org.apache.kafka.common.security.plain.PlainLoginModule required username=\"$ConnectionString\" password=\"${env:EVENTHUB_CONNECTION_STRING}\";"
}
```

#### 4. **Use Least Privilege SAS Keys**

Instead of `RootManageSharedAccessKey`, create specific keys:

```powershell
# Create send-only key for producer
az eventhubs namespace authorization-rule create `
  --resource-group RWG-ML-POC `
  --namespace-name rwg-ml-poc `
  --name mm2-producer-key `
  --rights Send
```

#### 5. **Use Managed Identity (Best for Production)**

For production, use Azure Managed Identity instead of connection strings:

1. Enable Managed Identity on your Kafka Connect cluster
2. Grant Event Hubs Data Owner role to the identity
3. Update connector config to use OAuth

### Immediate Actions

1. ✅ **Verify `.gitignore`** includes `*mm2-connector-config*.json` (except templates)
2. ⚠️ **Check Git History** - If secrets were committed, rotate keys immediately
3. ✅ **Use Environment Variables** - Load connection strings from environment
4. ✅ **Restrict Access** - Limit who can view these configuration files

### Environment Variable Approach

Instead of hardcoding:

```json
{
  "target.sasl.jaas.config": "org.apache.kafka.common.security.plain.PlainLoginModule required username=\"$ConnectionString\" password=\"${env:EVENTHUB_CONNECTION_STRING}\";"
}
```

Set environment variable:
```powershell
$env:EVENTHUB_CONNECTION_STRING = "Endpoint=sb://..."
```

### Current Files Status

- ✅ `mm2-connector-config-template.json` - Safe (no secrets)
- ⚠️ `mm2-connector-config-ref_bizunit.json` - Contains connection string (in `.gitignore`)
- ⚠️ `mm2-connector-config.json` - Contains placeholder (safe)

### Next Steps

1. **For PoC/Testing**: Current approach is acceptable, but rotate keys after testing
2. **For Production**: 
   - Move to Azure Key Vault
   - Use Managed Identity
   - Create least-privilege SAS keys
   - Never commit secrets to version control

