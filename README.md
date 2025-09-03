# LangChain-Runnable

A comprehensive implementation and demonstration of LangChain's Runnable interface for building composable and chainable AI applications.

## Overview

This repository provides practical examples and implementations of LangChain's Runnable interface, which is the foundation for creating modular, composable, and maintainable AI workflows. The Runnable interface enables you to build complex chains by connecting simple, reusable components.

## Features

- **Modular Components**: Reusable Runnable implementations for common AI tasks
- **Chain Composition**: Examples of combining multiple Runnables into complex workflows
- **Async Support**: Full asynchronous operation support for scalable applications
- **Error Handling**: Robust error handling and retry mechanisms
- **Streaming**: Support for streaming responses and real-time processing
- **Parallel Execution**: Parallel processing capabilities for improved performance

## Installation

```bash
# Clone the repository
git clone https://github.com/Void-Anvesha/LangChain-Runnable.git
cd LangChain-Runnable

# Install dependencies
pip install -r requirements.txt
```

## Dependencies

```
langchain>=0.1.0
langchain-core>=0.1.0
langchain-community>=0.0.10
python-dotenv>=1.0.0
```

## Quick Start

### Basic Runnable Implementation

```python
from langchain_core.runnables import Runnable
from langchain_core.prompts import PromptTemplate
from langchain.llms import OpenAI

# Create a simple chain
prompt = PromptTemplate.from_template("Tell me a joke about {topic}")
llm = OpenAI(temperature=0.7)

# Compose the chain using the pipe operator
chain = prompt | llm

# Execute the chain
result = chain.invoke({"topic": "programming"})
print(result)
```

### Advanced Chain Composition

```python
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def format_response(response):
    return f"🤖 AI Response: {response}"

# Create a more complex chain
advanced_chain = (
    RunnablePassthrough.assign(
        formatted_topic=lambda x: x["topic"].upper()
    )
    | prompt
    | llm
    | StrOutputParser()
    | RunnableLambda(format_response)
)

result = advanced_chain.invoke({"topic": "artificial intelligence"})
```

## Project Structure

```
LangChain-Runnable/
├── src/
│   ├── runnables/
│   │   ├── __init__.py
│   │   ├── base.py           # Base runnable implementations
│   │   ├── chains.py         # Chain compositions
│   │   └── custom.py         # Custom runnable components
│   ├── examples/
│   │   ├── basic_usage.py    # Simple examples
│   │   ├── advanced_chains.py # Complex chain examples
│   │   └── streaming.py      # Streaming implementations
│   └── utils/
│       ├── helpers.py        # Utility functions
│       └── config.py         # Configuration management
├── tests/
│   ├── test_runnables.py
│   └── test_chains.py
├── notebooks/
│   ├── tutorial.ipynb        # Interactive tutorial
│   └── examples.ipynb        # Example implementations
├── requirements.txt
├── .env.example
└── README.md
```

## Examples

### 1. Simple Text Processing Chain

```python
from src.runnables.chains import create_text_processor

# Create a text processing chain
processor = create_text_processor()
result = processor.invoke({"text": "Hello, world!"})
```

### 2. RAG (Retrieval-Augmented Generation) Chain

```python
from src.runnables.chains import create_rag_chain
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

# Setup vector store
vectorstore = Chroma(embedding_function=OpenAIEmbeddings())
rag_chain = create_rag_chain(vectorstore)

result = rag_chain.invoke({"query": "What is machine learning?"})
```

### 3. Parallel Processing

```python
from langchain_core.runnables import RunnableParallel

# Create parallel processing chain
parallel_chain = RunnableParallel(
    summary=summary_chain,
    keywords=keyword_extraction_chain,
    sentiment=sentiment_analysis_chain
)

results = parallel_chain.invoke({"text": "Your input text here"})
```

## Configuration

Create a `.env` file based on `.env.example`:

```bash
# API Keys
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Model Configuration
DEFAULT_MODEL=gpt-3.5-turbo
TEMPERATURE=0.7
MAX_TOKENS=1000

# Other Configuration
LOG_LEVEL=INFO
```

## Advanced Features

### Custom Runnable Components

Create your own Runnable components by inheriting from the base class:

```python
from langchain_core.runnables import Runnable
from typing import Any, Dict

class CustomProcessor(Runnable):
    def invoke(self, input: Dict[str, Any]) -> Dict[str, Any]:
        # Your custom logic here
        processed_data = self.process(input)
        return processed_data
    
    def process(self, data):
        # Implementation details
        pass
```

### Streaming Support

```python
# Enable streaming for real-time responses
for chunk in chain.stream({"topic": "space exploration"}):
    print(chunk, end="", flush=True)
```

### Error Handling

```python
from langchain_core.runnables import RunnableConfig

config = RunnableConfig(
    max_retries=3,
    retry_delay=1.0
)

try:
    result = chain.invoke(input_data, config=config)
except Exception as e:
    print(f"Chain execution failed: {e}")
```

## Testing

Run the test suite:

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest tests/ --cov=src

# Run specific test file
python -m pytest tests/test_runnables.py -v
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install

# Run code formatting
black src/
isort src/

# Run linting
flake8 src/
```

## Use Cases

This repository demonstrates solutions for:

- **Document Processing**: Automated document analysis and summarization
- **Question Answering**: Building QA systems with retrieval augmentation
- **Content Generation**: Creative writing and content creation pipelines
- **Data Analysis**: Processing and analyzing structured/unstructured data
- **Chatbots**: Building conversational AI applications
- **Workflow Automation**: Automating complex multi-step processes

## Performance Considerations

- **Async Operations**: Use async methods for better concurrent processing
- **Batch Processing**: Process multiple inputs simultaneously when possible
- **Caching**: Implement caching for frequently accessed data
- **Resource Management**: Monitor memory usage with large document processing

## Troubleshooting

### Common Issues

1. **API Rate Limits**: Implement exponential backoff and respect rate limits
2. **Memory Issues**: Use streaming for large datasets
3. **Timeout Errors**: Adjust timeout settings in RunnableConfig
4. **Model Compatibility**: Ensure your model supports the required features

## Resources

- [LangChain Documentation](https://docs.langchain.com/)
- [Runnable Interface Guide](https://docs.langchain.com/docs/expression_language/)
- [LangChain Community](https://github.com/langchain-ai/langchain)
- [Examples and Tutorials](https://github.com/langchain-ai/langchain/tree/master/docs/docs/expression_language)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- LangChain team for the excellent framework
- OpenAI for providing powerful language models
- The open-source community for continuous improvements

## Contact

- **Author**: Void-Anvesha
- **GitHub**: [@Void-Anvesha](https://github.com/Void-Anvesha)
- **Repository**: [LangChain-Runnable](https://github.com/Void-Anvesha/LangChain-Runnable)

---

⭐ If you find this project helpful, please consider giving it a star!

## Changelog

### v1.0.0
- Initial release with basic Runnable implementations
- Added examples for common use cases
- Implemented streaming and async support
- Added comprehensive test suite
