# DeployHub Sample App

A tiny Flask app with a Dockerfile, made to test DeployHub Lite.

## How to use with DeployHub
1. Create a **public** GitHub repository and upload these files to its root.
2. Open DeployHub, log in and fill the form:
   - Repo URL: `https://github.com/<your-username>/<repo-name>`
   - Name: for example `sampleapp` (lowercase letters, numbers, hyphen)
   - Port: **5000**
3. Click Deploy. When the status becomes Running, open the URL shown.

## Run locally
```
docker build -t sample-app .
docker run -p 5000:5000 sample-app
```
Open http://localhost:5000
