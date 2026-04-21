import pytest
from unittest.mock import patch, MagicMock
from src.T1 import T1

@pytest.fixture
def mock_response():
    return {
        "sftp": [
            {
                "Control": "Tenneco",
                "Timer": "300",
                "Extencion": ".txt",
                "nwd_ip": "192.168.1.100",
                "nwd_path": "/backup",
                "nwd_user": "user_nwd",
                "nwd_pass": "pass_nwd",
                "nwd_drive": "Z:",
                "sftp_host": "sftp.example.com",
                "sftp_port": "22",
                "sftp_user": "user_sftp",
                "sftp_pass": "pass_sftp",
                "sftp_rdir": "/remote"
            }
        ]
    }

def test_t1_initialization_success(mock_response):
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = mock_response
        
        config = T1()
        
        assert config.CONTROL == "Tenneco"
        assert config.TIMER == 300
        assert config.SFTP_PORT == 22
        assert config.Autorizado is True

def test_t1_initialization_empty_list():
    with patch('requests.get') as mock_get:
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {"sftp": []}
        
        config = T1()
        
        assert config.Autorizado is False

def test_t1_initialization_error():
    with patch('requests.get') as mock_get:
        mock_get.side_effect = Exception("Connection Error")
        
        config = T1()
        
        assert config.Autorizado is False
