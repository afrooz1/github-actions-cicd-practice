
# GitHub Actions CI/CD Practice

A beginner-friendly project for learning GitHub Actions and CI/CD automation.

## Project Structure

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml
├── app.txt
└── README.md
```

## CI Pipeline

The workflow runs automatically on:

- Pushes to the `main` branch
- Pull requests targeting `main`

### Build Job
- Checks out the repository.
- Displays application content.
- Runs a build demonstration.

### Test Job
- Runs after the build job succeeds.
- Checks whether `app.txt` exists.
- Runs a test demonstration.

## Technologies

- Git
- GitHub
- GitHub Actions
- Ubuntu GitHub-hosted runners
- YAML
