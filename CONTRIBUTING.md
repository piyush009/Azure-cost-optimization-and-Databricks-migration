# Contributing to Databricks Migration Project

Thank you for your interest in contributing to this project!

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a feature branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test your changes
6. Commit your changes: `git commit -m "Add your feature"`
7. Push to your fork: `git push origin feature/your-feature-name`
8. Create a Pull Request

## Development Setup

1. Install Python 3.8 or higher
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Install Terraform (if working on infrastructure):
   - Download from https://www.terraform.io/downloads
   - Or use `brew install terraform` (macOS) or `choco install terraform` (Windows)

## Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and small
- Add comments for complex logic

## Testing

- Test your changes locally before submitting
- Ensure scripts run without errors
- Validate Terraform configurations with `terraform validate`

## Documentation

- Update README files when adding new features
- Add comments to complex code sections
- Update migration guides if workflow changes

## Pull Request Process

1. Ensure your code follows the project's style guidelines
2. Update documentation as needed
3. Ensure all tests pass
4. Request review from maintainers
5. Address any feedback

## Areas for Contribution

- Cost analysis improvements
- Additional migration examples
- Performance benchmarking tools
- Security configurations
- Monitoring dashboards
- Documentation improvements

## Questions?

Open an issue for questions or discussions about the project.

