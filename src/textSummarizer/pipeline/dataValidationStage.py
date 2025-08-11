from textSummarizer.config.configuration import ConfigurationManager
from textSummarizer.components.dataValidation import DataValidation

def runValidationPipeline():
    try:

        configManager = ConfigurationManager()
        validationConfig = configManager.getDataValidationConfiguration()
        DataValidationObj = DataValidation(validationConfig)
        DataValidationObj.run()
    except Exception as e:
        raise e