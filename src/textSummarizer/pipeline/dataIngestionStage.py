from textSummarizer.components.dataIngestion import DataIngestion
from textSummarizer.config.configuration import ConfigurationManager


def runDataIngestion():
    try:

        configManager = ConfigurationManager()
        dataIngestionConfig = configManager.getDataIngestionConfig()
        dataIngestionObj = DataIngestion(dataIngestionConfig)
        dataIngestionObj.run()
    except Exception as e:
        raise e