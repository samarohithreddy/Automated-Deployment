
# Automated Deployment Strategy Using GitHub Actions

## 1. Project Overview

This project demonstrates an automated CI/CD pipeline using GitHub Actions.

The pipeline automates application testing and deployment across three environments:
- Development
- Testing
- Production

Production deployment requires manual approval from an authorized reviewer.

## 2. Technologies Used

- Python 3.11
- Git and GitHub
- GitHub Actions
- YAML
- Python unittest

## 3. Project Architecture

Developer
    |
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    v
Build and Automated Testing
    |
    v
Development Environment
    |
    v
Testing Environment
    |
    v
Manual Production Approval
    |
    v
Production Environment

## 4. Features

- Automated application testing.
- Environment-specific configuration.
- Sequential deployment workflow.
- Production approval mechanism.
- Deployment status records.
- Automated workflow execution on code push.

## 5. Execution

Run the application:

python3 app/main.py

Run automated tests:

python3 -m unittest discover -s tests -p "test_*.py" -v

## 6. GitHub Actions

The GitHub Actions workflow is located at:

.github/workflows/deployment.yml

The workflow runs automatically when code is pushed to the main branch.

## 7. Result

The CI/CD pipeline successfully executes automated tests and progresses through development and testing environments. Production deployment is protected by a manual approval mechanism.

## 8. Conclusion

This project demonstrates how CI/CD automation improves release consistency, reduces manual work, detects errors early, and provides controlled production deployments.
