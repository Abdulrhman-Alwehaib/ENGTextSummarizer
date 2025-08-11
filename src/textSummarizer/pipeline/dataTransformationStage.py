from textSummarizer.config.configuration import ConfigurationManager
from textSummarizer.components.dataTransformation import DataTransformation
def runTransformationPipeline():
    try:

        configManager = ConfigurationManager()
        TransformationConfig = configManager.getDataTransformationConfiguration()
        DataValidationObj = DataTransformation(TransformationConfig)
        DataValidationObj.run()
    except Exception as e:
        raise e