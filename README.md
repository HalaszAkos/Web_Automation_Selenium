# Web Automation Selenium Project

Comprehensive Selenium WebDriver automation framework for testing course enrollment functionality on the LetSkodeit platform.

## 🎯 Project Overview

This project demonstrates advanced test automation using Selenium WebDriver with Python, implementing the Page Object Model pattern for maintainable and scalable test automation.

### Key Features
- **Page Object Model (POM)** architecture
- **Data-driven testing** with CSV and multiple datasets
- **Custom logging** system with file and console output
- **Action Chains** for complex user interactions (payment forms)
- **Pytest and unittest** framework support
- **Cross-browser testing** capability
- **Automated WebDriver management** with WebDriverManager

## 📁 Project Structure

```
practice2/
│
├── pages/                          # Page Object Model classes
│   ├── base/
│   │   └── basepage.py            # Base page with common methods
│   ├── login/
│   │   └── login_page.py          # Login page functionality
│   └── courses/
│       └── register_courses_pages.py  # Course enrollment functionality
│
├── tests/                          # Test cases and suites
│   ├── login/
│   │   └── log_in_test.py         # Login tests (pytest)
│   ├── courses/
│   │   ├── register_courses_tests.py              # Basic enrollment tests (pytest)
│   │   ├── register_courses_tests_multiple_data_set.py  # DDT with ddt library (unittest)
│   │   └── register_courses_tests_csv_data.py     # CSV data-driven tests (unittest)
│   └── test_suite_demo.py         # Test suite runner (unittest)
│
├── utilities/                      # Helper utilities
│   ├── custom_logger.py          # Logging configuration
│   ├── read_data.py              # CSV data reader
│   └── teststatus.py             # Test result utilities
│
├── conftest.py                    # Pytest configuration and fixtures
├── selenium_driver.py             # WebDriver wrapper with custom methods
├── testdata.csv                   # Test data for data-driven tests
└── automation*.log                # Test execution logs
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Chrome browser
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/HalaszAkos/Web_Automation_Selenium.git
   cd Web_Automation_Selenium
   ```

2. **Create virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Required Dependencies

Create a `requirements.txt` file with:

```
selenium==4.15.2
webdriver-manager==4.0.1
pytest==7.4.3
pytest-ordering==0.6
ddt==1.7.1
```

## 🧪 Running Tests

### Individual Test Files

```bash
# Login tests (pytest)
pytest tests/login/log_in_test.py -v -s

# Basic enrollment tests (pytest)
pytest tests/courses/register_courses_tests.py -v -s

# Multiple dataset tests (unittest with ddt)
pytest tests/courses/register_courses_tests_multiple_data_set.py -v -s

# CSV data-driven tests (unittest)
pytest tests/courses/register_courses_tests_csv_data.py -v -s
```

### Test Suite Runner

```bash
# Run all unittest-compatible tests together
cd tests
python test_suite_demo.py
```

### Running with Different Verbosity

```bash
# Detailed output with live logs
pytest tests/ -v -s --tb=short

# Quiet mode
pytest tests/ -q

# Generate HTML report
pytest tests/ --html=report.html --self-contained-html
```

## 📊 Test Data Management

### CSV Data Testing
- Test data stored in `testdata.csv`
- Automatically parsed by `utilities/read_data.py`
- Supports multiple test scenarios

### Multiple Dataset Testing
- Uses `ddt` (Data-Driven Testing) library
- Embedded test data in test methods
- Supports tuple-based test parameters

## 🔧 Framework Components

### WebDriver Management
- **Automatic driver management** with WebDriverManager
- **Cross-browser support** (Chrome, Firefox, Edge)
- **Headless execution** capability
- **Custom wait strategies** and element interactions

### Action Chains Implementation
- **Payment form handling** with ActionChains
- **Human-like typing simulation** for security-sensitive fields
- **Character-by-character input** with configurable delays
- **Robust element interaction** for dynamic content

### Logging System
- **Dual output**: Console and file logging
- **Configurable log levels** (DEBUG, INFO, WARNING, ERROR)
- **Automatic log rotation** and timestamping
- **Test-specific log files** for debugging

### Page Object Model
- **Inheritance-based structure** with BasePage
- **Reusable components** and methods
- **Maintainable locator management**
- **Separation of test logic and page interactions**

## 🎯 Test Scenarios

### Login Functionality
- Valid user authentication
- Session management
- Error handling for invalid credentials

### Course Enrollment Process
1. **Navigation** to course catalog
2. **Search and filtering** course options
3. **Course selection** and enrollment initiation
4. **Payment form interaction** (with ActionChains)
5. **Error validation** for invalid payment data
6. **Multi-course testing** with data-driven approach

## 🐛 Troubleshooting

### Common Issues

**Import Errors**
```bash
ModuleNotFoundError: No module named 'pages'
```
*Solution*: Run tests from the project root directory

**WebDriver Issues**
```bash
WebDriverException: Message: 'chromedriver' executable needs to be in PATH
```
*Solution*: WebDriverManager handles this automatically, ensure it's installed

**Payment Form Errors**
```bash
invalid element state
```
*Solution*: Framework uses ActionChains to handle payment provider restrictions

### Browser Compatibility

| Browser | Status | Notes |
|---------|--------|-------|
| Chrome | ✅ Fully Supported | Default browser |
| Firefox | ✅ Supported | Requires GeckoDriver |
| Edge | ✅ Supported | Windows 10+ |
| Safari | ⚠️ Limited | macOS only |

## 📈 Advanced Features

### Data-Driven Testing Patterns
- **CSV integration** for external test data
- **Parameterized tests** with pytest.mark.parametrize
- **DDT library** for unittest compatibility
- **Dynamic test generation** based on data sets

### Custom Wait Strategies
- **Smart waiting** for dynamic elements
- **Retry mechanisms** for flaky elements
- **Timeout configuration** per test scenario
- **Expected conditions** for reliable synchronization

### Cross-Platform Support
- **Windows PowerShell** and Command Prompt
- **macOS Terminal** and Linux Bash
- **CI/CD integration** ready
- **Docker containerization** support

## 🔒 Security Considerations

- **No real payment data** stored in repository
- **Test credentials** for demo environment only
- **ActionChains** for bypassing automation detection
- **Secure handling** of sensitive form fields

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 style guidelines
- Add docstrings to all methods
- Include test cases for new features
- Update README for significant changes

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Halász Ákos** - [GitHub Profile](https://github.com/HalaszAkos)

## 🙏 Acknowledgments

- Selenium WebDriver community
- pytest framework contributors
- LetSkodeit testing platform
- WebDriverManager project

---

## 📞 Support

For questions, issues, or contributions:
- Open an [Issue](https://github.com/HalaszAkos/Web_Automation_Selenium/issues)
- Contact: [Your Email]
- Documentation: [Project Wiki](https://github.com/HalaszAkos/Web_Automation_Selenium/wiki)

---

*Last Updated: October 2025*