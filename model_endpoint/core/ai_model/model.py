"""
Template for implementing a model class
Change implementation details and add new functions based on your needs
"""
import joblib

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_percentage_error

from core.ai_model.model_config import load_model_config
from structure_models.models import PredictionOutput, PredictionInput, TrainingInput
from core.ai_model.data_cleaner import DataCleaner
from model_endpoint.core.ai_model.data_processor import DataProcessor



class ModelClass:
    def __init__(self, path):
        self.path = path
        self.model = self._load_model()
        self.processor = DataProcessor()

        # load model configurations
        self.target_column = None
        self.feature_columns = None
        self.test_size = None
        self.random_state = None
        self._load_model_config()

    def _load_model_config(self):
        model_config= load_model_config()
        self.target_column = model_config.target_column
        self.feature_columns = model_config.feature_columns
        self.test_size = model_config.test_size
        self.random_state = model_config.random_state

    def _load_model(self)->LinearRegression:
        try:
            return joblib.load(self.path)
        except Exception as e:
            print(e)
            return LinearRegression()

    def _save_model(self)->None:
        joblib.dump(value=self.model, filename=self.path)

    def _parse_api_input(self, data:list[TrainingInput]|list[PredictionInput])->pd.DataFrame:
        data_dict: list[dict] = [item.model_dump() for item in data]
        data_df = pd.DataFrame(data=data_dict)
        return data_df

    def _create_train_test_split(self, data: pd.DataFrame)->tuple[pd.DataFrame]:
        test_df = data.sample(frac=self.test_size, random_state=self.random_state)
        train_df = data.drop(test_df.index)
        return train_df, test_df

    def _prepare_train_data(self, data:pd.DataFrame)->tuple:
        cleaner = DataCleaner(df=data, is_train=True)
        cleaner.clean_data()
        cleaner.remove_invalid_records()
        data = cleaner.create_output_files()
        data = self.processor.preprocess_data(data)

        train, test = self._create_train_test_split(data)
        x_train = train[self.feature_columns]
        y_train = train[self.target_column]
        x_test = test[self.feature_columns]
        y_test = test[self.target_column]
        return x_train, y_train, x_test, y_test
    
    def _prepare_inference_data(self, data:pd.DataFrame):
        cleaner = DataCleaner(df=data, is_train=False)
        cleaner.clean_data()
        cleaner.remove_invalid_records()
        data = cleaner.create_output_files()
        data = self.processor.preprocess_data(data)
        return data
    
    def evaluate(self, y_true, y_pred)->dict:
        # Calculate metrics
        mse = mean_squared_error(y_true, y_pred)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_true, y_pred)
        mape = mean_absolute_percentage_error(y_true, y_pred)
        
        # Create feature importance dictionary
        feature_importance = dict(zip(self.feature_columns, self.model.coef_))
        return {
            'mse': mse,
            'rmse': rmse,
            'r2': r2,
            'mape': mape,
            'coefficients': feature_importance,
            'intercept': self.model.intercept_
        }

    def train(self, data):
        # preprocess and split the data
        data:pd.DataFrame = self._parse_api_input(data)
        x_train, y_train, x_test, y_test = self._prepare_train_data(data)

        self.model.fit(x_train, y_train)
        
        # evaluate training
        y_pred = self.model.predict(x_test)
        eval_results = self.evaluate(y_true=y_test, y_pred=y_pred)
        self._save_model()
        
        return eval_results
    
    def predict(self, data:PredictionInput) -> PredictionOutput:
        """Make predictions for new data"""

        data: pd.DataFrame = self._parse_api_input(data)
        inference_input = self._prepare_inference_data(data)

        model_prediction = self.model.predict(inference_input[self.feature_columns])

        prediction_output = PredictionOutput(prediction=model_prediction)
        
        return prediction_output
