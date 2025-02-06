# Bible AI Assistant 📖

## Overview
Bible AI Assistant is an intelligent application that helps users find relevant biblical scriptures using natural language queries. It combines modern AI technology with biblical knowledge to make scripture discovery more accessible and intuitive.

## Features
- 🔍 Natural language scripture search
- 📝 Contextual understanding of biblical stories and themes
- 📊 Clean and intuitive user interface
- 🚀 Fast response times with local caching
- 📺 Scripture projection capabilities (future feature)
- 💾 Offline capabilities with local model support (coming soon)

## Tech Stack
- **Frontend**: Streamlit
- **AI/ML**: Azure OpenAI API
- **Database**: SQLite (for caching)
- **Language**: Python 3.8+
- **Dependencies**: OpenAI, Streamlit, Python-dotenv

## Installation

### Prerequisites
- Python 3.8 or higher
- Git
- Azure OpenAI API access

### Setup
1. Clone the repository:
```bash
git clone https://github.com/amaha2428/Bible-AI-Assistant.git
cd bible-ai-assistant
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file with your credentials:
```env
GITHUB_TOKEN=your_azure_openai_api_key_here
```

### Running the Application
```bash
streamlit run app.py
```

## Usage
1. Enter your query in the search box
2. Click "Search Scripture" or press Enter
3. View the relevant scripture results
4. Use the projection button for display (working on it)

## Features in Detail

### AI-Powered Search
- Natural language understanding
- Context-aware scripture retrieval
- Support for stories and themes
- Multiple translation support

### Local Caching (working on it)
- SQLite-based caching system
- Configurable cache duration
- Cache management interface
- Offline access to previously searched content

### Performance Optimizations
- Response caching
- Efficient API usage
- Streamlined UI updates

## Future Enhancements
- [ ] BERT model fine-tuning for offline processing
- [ ] Multi-display projection support
- [ ] Additional Bible translations
- [ ] Advanced search filters
- [ ] Mobile application support

## Project Structure
```
bible-ai-assistant/
├── app.py              # Main application file
├── requirements.txt    # Project dependencies
├── .env               # Environment variables
├── README.md          # Project documentation
├── bible_scripture_cache.db  # Local cache database (To be implemented)
└── models/            # Directory for local AI models (To be implemented)
```

## Contributing
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## Troubleshooting

### Common Issues
1. API Connection Issues
   - Check API key in .env file
   - Verify internet connection
   - Confirm Azure OpenAI service status

2. Performance Issues
   - Monitor cache size
   - Check system resources
   - Optimize search queries

## License
This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments
- Azure OpenAI for AI capabilities
- Streamlit for the UI framework
- Open source community contributors

## Contact
For support or queries, please open an issue in the repository or contact the maintainers.

---
Made with ❤️ for the Bible study community
