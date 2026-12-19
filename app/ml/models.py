"""
Advanced Machine Learning Models for Options Trading Platform.

This module implements sophisticated ML models for volatility forecasting,
option pricing, risk prediction, and market regime detection.
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Tuple, Any
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.model_selection import train_test_split, TimeSeriesSplit
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout, Bidirectional
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import statsmodels.api as sm
from arch import arch_model
import warnings
warnings.filterwarnings('ignore')

class VolatilityLSTM:
    """LSTM model for volatility forecasting."""
    
    def __init__(self, sequence_length: int = 60, features: int = 5):
        self.sequence_length = sequence_length
        self.features = features
        self.model = None
        self.scaler = StandardScaler()
        self.is_fitted = False
        
    def create_model(self) -> Sequential:
        """Create LSTM model architecture."""
        model = Sequential([
            LSTM(128, return_sequences=True, input_shape=(self.sequence_length, self.features)),
            Dropout(0.2),
            LSTM(64, return_sequences=True),
            Dropout(0.2),
            LSTM(32, return_sequences=False),
            Dropout(0.2),
            Dense(16, activation='relu'),
            Dense(1, activation='linear')
        ])
        
        model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        return model
    
    def prepare_data(self, data: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """Prepare data for LSTM training."""
        # Calculate features
        data['returns'] = data['close'].pct_change()
        data['volatility'] = data['returns'].rolling(window=20).std()
        data['high_low_ratio'] = data['high'] / data['low']
        data['volume_ratio'] = data['volume'] / data['volume'].rolling(window=20).mean()
        data['price_momentum'] = data['close'] / data['close'].shift(5)
        
        # Drop NaN values
        data = data.dropna()
        
        # Prepare sequences
        X, y = [], []
        for i in range(self.sequence_length, len(data)):
            X.append(data[['returns', 'volatility', 'high_low_ratio', 'volume_ratio', 'price_momentum']].iloc[i-self.sequence_length:i].values)
            y.append(data['volatility'].iloc[i])
        
        return np.array(X), np.array(y)
    
    def fit(self, data: pd.DataFrame, epochs: int = 100, batch_size: int = 32) -> Dict[str, List[float]]:
        """Train the LSTM model."""
        X, y = self.prepare_data(data)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train.reshape(-1, X_train.shape[-1])).reshape(X_train.shape)
        X_test_scaled = self.scaler.transform(X_test.reshape(-1, X_test.shape[-1])).reshape(X_test.shape)
        
        # Create and train model
        self.model = self.create_model()
        
        callbacks = [
            EarlyStopping(patience=10, restore_best_weights=True),
            ReduceLROnPlateau(patience=5, factor=0.5)
        ]
        
        history = self.model.fit(
            X_train_scaled, y_train,
            epochs=epochs,
            batch_size=batch_size,
            validation_data=(X_test_scaled, y_test),
            callbacks=callbacks,
            verbose=0
        )
        
        self.is_fitted = True
        
        return {
            'loss': history.history['loss'],
            'val_loss': history.history['val_loss'],
            'mae': history.history['mae'],
            'val_mae': history.history['val_mae']
        }
    
    def predict(self, data: pd.DataFrame) -> np.ndarray:
        """Predict volatility."""
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction")
        
        X, _ = self.prepare_data(data)
        X_scaled = self.scaler.transform(X.reshape(-1, X.shape[-1])).reshape(X.shape)
        
        return self.model.predict(X_scaled)

class NeuralOptionPricing:
    """Neural network for option pricing."""
    
    def __init__(self, hidden_layers: List[int] = [128, 64, 32]):
        self.hidden_layers = hidden_layers
        self.model = None
        self.scaler_X = StandardScaler()
        self.scaler_y = StandardScaler()
        self.is_fitted = False
        
    def create_model(self, input_dim: int) -> Sequential:
        """Create neural network architecture."""
        model = Sequential()
        
        # Input layer
        model.add(Dense(self.hidden_layers[0], activation='relu', input_dim=input_dim))
        model.add(Dropout(0.3))
        
        # Hidden layers
        for units in self.hidden_layers[1:]:
            model.add(Dense(units, activation='relu'))
            model.add(Dropout(0.2))
        
        # Output layer
        model.add(Dense(1, activation='linear'))
        
        model.compile(
            optimizer=Adam(learning_rate=0.001),
            loss='mse',
            metrics=['mae']
        )
        
        return model
    
    def prepare_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """Prepare features for option pricing."""
        features = pd.DataFrame()
        
        # Basic option features
        features['spot_price'] = data['spot_price']
        features['strike_price'] = data['strike_price']
        features['time_to_expiry'] = data['time_to_expiry']
        features['volatility'] = data['volatility']
        features['risk_free_rate'] = data['risk_free_rate']
        
        # Derived features
        features['moneyness'] = np.log(data['spot_price'] / data['strike_price'])
        features['time_sqrt'] = np.sqrt(data['time_to_expiry'])
        features['vol_sqrt'] = np.sqrt(data['volatility'])
        features['rate_time'] = data['risk_free_rate'] * data['time_to_expiry']
        
        # Option type encoding
        features['is_call'] = (data['option_type'] == 'call').astype(int)
        
        return features
    
    def fit(self, data: pd.DataFrame, epochs: int = 200, batch_size: int = 32) -> Dict[str, List[float]]:
        """Train the neural network."""
        X = self.prepare_features(data)
        y = data['option_price']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Scale features
        X_train_scaled = self.scaler_X.fit_transform(X_train)
        X_test_scaled = self.scaler_X.transform(X_test)
        
        # Scale target
        y_train_scaled = self.scaler_y.fit_transform(y_train.values.reshape(-1, 1)).flatten()
        y_test_scaled = self.scaler_y.transform(y_test.values.reshape(-1, 1)).flatten()
        
        # Create and train model
        self.model = self.create_model(X_train.shape[1])
        
        callbacks = [
            EarlyStopping(patience=15, restore_best_weights=True),
            ReduceLROnPlateau(patience=10, factor=0.5)
        ]
        
        history = self.model.fit(
            X_train_scaled, y_train_scaled,
            epochs=epochs,
            batch_size=batch_size,
            validation_data=(X_test_scaled, y_test_scaled),
            callbacks=callbacks,
            verbose=0
        )
        
        self.is_fitted = True
        
        return {
            'loss': history.history['loss'],
            'val_loss': history.history['val_loss'],
            'mae': history.history['mae'],
            'val_mae': history.history['val_mae']
        }
    
    def predict(self, data: pd.DataFrame) -> np.ndarray:
        """Predict option prices."""
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction")
        
        X = self.prepare_features(data)
        X_scaled = self.scaler_X.transform(X)
        
        y_pred_scaled = self.model.predict(X_scaled)
        return self.scaler_y.inverse_transform(y_pred_scaled).flatten()

class GARCHModel:
    """GARCH model for volatility modeling."""
    
    def __init__(self, p: int = 1, q: int = 1, model_type: str = 'GARCH'):
        self.p = p
        self.q = q
        self.model_type = model_type
        self.model = None
        self.is_fitted = False
        
    def fit(self, returns: pd.Series) -> Dict[str, Any]:
        """Fit GARCH model to returns."""
        # Remove mean
        returns_centered = returns - returns.mean()
        
        # Fit GARCH model
        self.model = arch_model(
            returns_centered,
            vol=self.model_type,
            p=self.p,
            q=self.q,
            dist='normal'
        )
        
        self.fitted_model = self.model.fit(disp='off')
        self.is_fitted = True
        
        return {
            'aic': self.fitted_model.aic,
            'bic': self.fitted_model.bic,
            'loglikelihood': self.fitted_model.loglikelihood,
            'params': self.fitted_model.params.to_dict()
        }
    
    def predict_volatility(self, horizon: int = 1) -> np.ndarray:
        """Predict volatility."""
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction")
        
        forecast = self.fitted_model.forecast(horizon=horizon)
        return np.sqrt(forecast.variance.values[-1, :])

class HiddenMarkovModel:
    """Hidden Markov Model for regime detection."""
    
    def __init__(self, n_states: int = 3):
        self.n_states = n_states
        self.model = None
        self.is_fitted = False
        
    def fit(self, data: pd.Series) -> Dict[str, Any]:
        """Fit HMM to data."""
        from hmmlearn import hmm
        
        # Prepare data
        X = data.values.reshape(-1, 1)
        
        # Create and fit model
        self.model = hmm.GaussianHMM(
            n_components=self.n_states,
            covariance_type="full",
            random_state=42
        )
        
        self.model.fit(X)
        self.is_fitted = True
        
        # Get regime sequence
        regime_sequence = self.model.predict(X)
        
        return {
            'n_states': self.n_states,
            'regime_sequence': regime_sequence,
            'transition_matrix': self.model.transmat_,
            'state_means': self.model.means_,
            'state_covars': self.model.covars_
        }
    
    def predict_regime(self, data: pd.Series) -> np.ndarray:
        """Predict regime for new data."""
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction")
        
        X = data.values.reshape(-1, 1)
        return self.model.predict(X)

class EnsembleRiskModel:
    """Ensemble model for risk prediction."""
    
    def __init__(self):
        self.models = {
            'random_forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'gradient_boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'neural_network': MLPRegressor(hidden_layer_sizes=(100, 50), max_iter=500, random_state=42)
        }
        self.scaler = StandardScaler()
        self.is_fitted = False
        
    def prepare_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """Prepare features for risk prediction."""
        features = pd.DataFrame()
        
        # Market features
        features['returns'] = data['returns']
        features['volatility'] = data['volatility']
        features['volume'] = data['volume']
        features['price'] = data['price']
        
        # Technical indicators
        features['sma_20'] = data['price'].rolling(window=20).mean()
        features['sma_50'] = data['price'].rolling(window=50).mean()
        features['rsi'] = self.calculate_rsi(data['price'])
        features['macd'] = self.calculate_macd(data['price'])
        
        # Risk features
        features['var_95'] = data['returns'].rolling(window=20).quantile(0.05)
        features['max_drawdown'] = self.calculate_max_drawdown(data['price'])
        
        return features.dropna()
    
    def calculate_rsi(self, prices: pd.Series, period: int = 14) -> pd.Series:
        """Calculate RSI indicator."""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def calculate_macd(self, prices: pd.Series, fast: int = 12, slow: int = 26) -> pd.Series:
        """Calculate MACD indicator."""
        ema_fast = prices.ewm(span=fast).mean()
        ema_slow = prices.ewm(span=slow).mean()
        macd = ema_fast - ema_slow
        return macd
    
    def calculate_max_drawdown(self, prices: pd.Series) -> pd.Series:
        """Calculate maximum drawdown."""
        rolling_max = prices.expanding().max()
        drawdown = (prices - rolling_max) / rolling_max
        return drawdown
    
    def fit(self, data: pd.DataFrame, target: str = 'var_95') -> Dict[str, float]:
        """Train ensemble model."""
        X = self.prepare_features(data)
        y = data[target].dropna()
        
        # Align X and y
        common_index = X.index.intersection(y.index)
        X = X.loc[common_index]
        y = y.loc[common_index]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train models
        predictions = {}
        scores = {}
        
        for name, model in self.models.items():
            model.fit(X_train_scaled, y_train)
            y_pred = model.predict(X_test_scaled)
            predictions[name] = y_pred
            
            # Calculate scores
            scores[name] = {
                'mse': mean_squared_error(y_test, y_pred),
                'mae': mean_absolute_error(y_test, y_pred),
                'r2': r2_score(y_test, y_pred)
            }
        
        self.is_fitted = True
        
        return scores
    
    def predict(self, data: pd.DataFrame) -> Dict[str, np.ndarray]:
        """Predict risk metrics using ensemble."""
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction")
        
        X = self.prepare_features(data)
        X_scaled = self.scaler.transform(X)
        
        predictions = {}
        for name, model in self.models.items():
            predictions[name] = model.predict(X_scaled)
        
        return predictions

class ModelManager:
    """Manager for all ML models."""
    
    def __init__(self):
        self.models = {}
        self.model_performance = {}
        
    def add_model(self, name: str, model: Any) -> None:
        """Add model to manager."""
        self.models[name] = model
    
    def train_model(self, name: str, data: pd.DataFrame, **kwargs) -> Dict[str, Any]:
        """Train a specific model."""
        if name not in self.models:
            raise ValueError(f"Model '{name}' not found")
        
        model = self.models[name]
        
        if hasattr(model, 'fit'):
            results = model.fit(data, **kwargs)
            self.model_performance[name] = results
            return results
        else:
            raise ValueError(f"Model '{name}' does not have a fit method")
    
    def predict(self, name: str, data: pd.DataFrame) -> np.ndarray:
        """Make predictions with a specific model."""
        if name not in self.models:
            raise ValueError(f"Model '{name}' not found")
        
        model = self.models[name]
        
        if hasattr(model, 'predict'):
            return model.predict(data)
        else:
            raise ValueError(f"Model '{name}' does not have a predict method")
    
    def get_model_performance(self, name: str) -> Dict[str, Any]:
        """Get performance metrics for a model."""
        return self.model_performance.get(name, {})
    
    def get_all_performance(self) -> Dict[str, Dict[str, Any]]:
        """Get performance metrics for all models."""
        return self.model_performance

# Example usage and model creation
def create_advanced_models() -> ModelManager:
    """Create and configure all advanced models."""
    manager = ModelManager()
    
    # Add models
    manager.add_model('volatility_lstm', VolatilityLSTM())
    manager.add_model('neural_option_pricing', NeuralOptionPricing())
    manager.add_model('garch_model', GARCHModel())
    manager.add_model('hmm_regime', HiddenMarkovModel())
    manager.add_model('ensemble_risk', EnsembleRiskModel())
    
    return manager
