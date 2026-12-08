# Python Web Application

Windows development → GitHub → Jenkins Ubuntu agent → Docker Hub → Kubernetes.

## Local Windows practice (VS Code PowerShell)
Install Python 3.12, Git and VS Code with Microsoft's Python extension. Open the project folder. Run:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m compileall app.py
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe app.py
.\.venv\Scripts\python.exe -m flask --app app run --host 127.0.0.1 --port 5000



```
Open http://localhost:8080, /health and /api/version. Expect three passing tests, status ok, version 1.0.0 and build local. Stop with Ctrl+C. Select .venv interpreter in VS Code. Gunicorn runs only in the Linux container.

http://localhost:5000/
http://localhost:5000/health
http://localhost:5000/api/version

## Before pushing
Replace YOUR_DOCKERHUB_USERNAME in Jenkinsfile with your Docker Hub username. Create a public Docker Hub repository named python-webapp. Create an empty GitHub repository named python-webapp-project. Do not commit secrets.

## Jenkins prerequisites
Existing controller and dedicated Ubuntu agent labeled python-agent, with compatible Java, Git, Python 3.12 + venv, Docker access and compatible kubectl. Install Pipeline, Git, Credentials Binding and JUnit plugins. Configure credentials dockerhub-credentials (username/token) and kubeconfig (secret file for dedicated lab cluster). Kubernetes API must be reachable, default namespace writable and NodePort 30080 available. Create Pipeline script from SCM job using Git, main branch and Jenkinsfile. The controller may retrieve Jenkinsfile; checkout scm and all build stages run on agent. Use Build Now. Verify rollout, Docker Hub tag and http://NODE_IP:30080. Restrict network access to trusted lab users.

## Validation status
Python syntax and YAML structure checked during preparation; dependency installation and runtime tests require a connected environment. Jenkins, Docker and Kubernetes must be rehearsed on actual lab infrastructure. Versions are example pins, not a security audit.
