# Python Application with CI/CD Pipeline

This is a **Python application** with **automated CI/CD** using GitHub Actions that demonstrates modern DevOps practices.

**Note:** This project is for learning purposes only. It demonstrates CI/CD concepts and GitHub Actions workflows. This was part of my learning process and journey in understanding DevOps practices.

## 📁 Project Files

```
Project/
├── app.py                        # Data generator (NumPy)
├── processor.py                  # Data processor (Pandas)
├── requirements.txt              # Python dependencies
├── .gitignore                    # Git ignore rules
├── .github/
│   └── workflows/
│       └── ci-cd.yml             # GitHub Actions configuration
└── README.md                     # Documentation
```

## 📋 File Details

| File | Purpose |
|------|---------|
| **app.py** | Generates random numbers using NumPy, runs once per execution |
| **processor.py** | Processes data using Pandas, runs once per execution |
| **requirements.txt** | Python dependencies: numpy==1.24.0, pandas==2.0.0 |
| **ci-cd.yml** | GitHub Actions workflow - runs tests and code automatically |

---

## 🚀 Running Locally

### Prerequisites
```bash
pip install -r requirements.txt
```

### Run the applications

```bash
# Terminal 1: Run data generator
python app.py

# Terminal 2: Run data processor (in another terminal)
python processor.py
```

**Expected output:**
```
[2026-01-13 10:30:45] Generated random numbers: [42 87 15 63 29]
Execution completed successfully!

[2026-01-13 10:30:46] Processing data with pandas...
[2026-01-13 10:30:46] Mean value: 55.0
[2026-01-13 10:30:46] Status: Service running successfully
Execution completed successfully!
```

---

## 🤖 CI/CD Pipeline

### What is CI/CD?

**CI** = Continuous Integration (Automated Testing)  
**CD** = Continuous Deployment (Automated Running)

### How It Works

```
Your Windows PC:
  1. Edit code
  2. Commit changes
  3. Push to GitHub
           ↓
GitHub's Ubuntu Server:
  4. Automatically receives your code
  5. Installs dependencies
  6. Runs linting (checks for errors)
  7. Runs app.py once
  8. Runs processor.py once
  9. Displays results
           ↓
You:
  10. See results in GitHub Actions tab
```

### Workflow Details

File: `.github/workflows/ci-cd.yml`

**Steps:**
1. **Trigger** - Runs when you push to `main` branch
2. **Setup** - Installs Python 3.10
3. **Dependencies** - Installs from requirements.txt
4. **Linting** - Checks for syntax errors
5. **Run app.py** - Executes data generator
6. **Run processor.py** - Executes data processor

---

## 📊 Key Features

- Automated Testing - Tests run on every push
- One-Time Execution - Scripts run once per push (efficient)
- Free CI/CD - GitHub Actions is free (2000 min/month for private repos)
- Full Logging - See all outputs in GitHub Actions tab
- Error Detection - Failed runs are caught immediately  

---

## 🔗 GitHub Actions Tab

1. Go to your GitHub repository
2. Click **Actions** tab
3. See workflow runs:
   - Green = Success
   - Red = Failed
4. Click on a run to see detailed logs

---

## 💡 Next Steps

1. Push code to GitHub - GitHub Actions runs automatically
2. Check GitHub Actions tab - See test results
3. Update code anytime - Push again for new run
4. Monitor logs - See what your code does on GitHub's server

---

## CI/CD Workflow File Explained

File: `.github/workflows/ci-cd.yml`

This file tells GitHub Actions what to do when you push code. Here's what each part means:

### Workflow Structure

**name: CI/CD Pipeline**
- This is the name of your workflow that appears in GitHub Actions tab

**on: push, pull_request**
- Tells GitHub when to run this workflow
- Runs on: push to main branch, or pull requests to main branch

**jobs:**
- Contains all the tasks that will run

---

### Job 1: Test Job

**Runs on: ubuntu-latest**
- Uses a free Ubuntu Linux server from GitHub
- Your Windows PC doesn't need to run anything

**Steps in Test Job:**

1. **Checkout code**
   - Gets your code from GitHub repository
   - Makes code available for testing

2. **Set up Python**
   - Installs Python 3.10 on the Ubuntu server
   - Prepares environment for running Python

3. **Install dependencies**
   - Runs: pip install -r requirements.txt
   - Downloads numpy and pandas packages
   - Makes them available for your scripts

4. **Run linting**
   - Checks your Python code for errors
   - Verifies syntax is correct
   - Uses flake8 tool

5. **Run app.py**
   - Executes your data generator script
   - Generates random numbers using numpy
   - Prints results to logs

6. **Run processor.py**
   - Executes your data processor script
   - Processes data using pandas
   - Prints results to logs

---

### What Each Line Means

```yaml
name: CI/CD Pipeline
```
- Name for your workflow (displayed in GitHub Actions tab)

```yaml
on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]
```
- Trigger: Run when code is pushed to main branch
- Also run when pull requests are made to main branch

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
```
- Start a job called "test"
- Run on latest Ubuntu Linux server (free)

```yaml
steps:
  - name: Checkout code
    uses: actions/checkout@v3
```
- Step 1: Get your code from GitHub
- actions/checkout@v3 = Official GitHub tool for this

```yaml
  - name: Set up Python
    uses: actions/setup-python@v4
    with:
      python-version: '3.10'
```
- Step 2: Install Python 3.10
- with: means additional settings/options

```yaml
  - name: Install dependencies
    run: |
      python -m pip install --upgrade pip
      pip install -r requirements.txt
```
- Step 3: Install required packages
- run: means execute these shell commands
- Installs: numpy, pandas from requirements.txt

```yaml
  - name: Run linting
    run: |
      pip install flake8
      flake8 . --count...
```
- Step 4: Check code for errors
- flake8 = tool that checks Python syntax
- . = check all Python files

```yaml
  - name: Run app.py
    run: python app.py
```
- Step 5: Execute app.py
- Generates random numbers

```yaml
  - name: Run processor.py
    run: python processor.py
```
- Step 6: Execute processor.py
- Processes data with pandas
