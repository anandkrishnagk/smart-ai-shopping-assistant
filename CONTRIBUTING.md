# Contributing to Smart AI Shopping Assistant

Thank you for your interest in contributing to this project! Here are some guidelines to help you get started.

## 🚀 Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yourusername/smart-ai-shopping-assistant.git
   ```
3. **Create a branch** for your feature:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## 🛠️ Development Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Ollama models**:
   ```bash
   ollama pull hf.co/CompendiumLabs/bge-base-en-v1.5-gguf
   ollama pull hf.co/bartowski/Llama-3.2-1B-instruct-GGUF
   ```

3. **Test the setup**:
   ```bash
   python rag_implementation.py  # Test RAG system
   python ai_system.py          # Test full system
   ```

## 📝 Code Style

- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and modular

## 🧪 Testing

- Test your changes thoroughly before submitting
- Ensure face recognition works with sample images
- Verify RAG recommendations are accurate
- Check that object detection performs well

## 📋 Pull Request Process

1. **Update documentation** if needed
2. **Test your changes** thoroughly
3. **Commit with clear messages**:
   ```bash
   git commit -m "Add: New feature description"
   ```
4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```
5. **Create a Pull Request** with:
   - Clear description of changes
   - Screenshots/videos if UI changes
   - Test results

## 🎯 Areas for Contribution

- **New Features**: Mobile app, voice interaction, cloud deployment
- **Performance**: Optimization of detection algorithms
- **Documentation**: Tutorials, examples, API docs
- **Testing**: Unit tests, integration tests
- **Bug Fixes**: Issue resolution and improvements

## 🐛 Reporting Issues

When reporting issues, please include:
- Python version and OS
- Steps to reproduce
- Expected vs actual behavior
- Screenshots/logs if applicable

## 💡 Feature Requests

For new features:
- Check existing issues first
- Provide clear use case description
- Consider implementation complexity
- Discuss with maintainers before large changes

## 📞 Questions?

Feel free to open an issue for questions or reach out to the maintainers.

Thank you for contributing! 🙏