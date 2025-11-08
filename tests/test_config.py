from omnicart_pipeline.config import ConfigManager
import pytest
from importlib import resources
from pathlib import Path
import shutil


# We test that the the config manager loads the settings correctly
def test_configmanager_loads_pipeline_cfg():
    config = ConfigManager()
    
    settings = config.settings()
    
    assert isinstance(settings, dict)
    assert "API" in config
    assert len(settings) > 0


# Let us test the sections
def test_configmanager_specific_sections(monkeypatch):
    config = ConfigManager()
    API_settings = config.settings('API')
    
    assert isinstance(API_settings, dict)
    assert "base_url" in API_settings
    

# Let us test after packaging
def test_configmanager_works_after_packaging(tmp_path):
    # Simulating reading a file to a fake installed pkg
    fake_pkg = tmp_path/'site-packages'/"omnicart_pipeline"
    
    # Ensuring the directories are created
    fake_pkg.mkdir(parents=True)
    
    # Copying the files
    shutil.copy("omnicart_pipeline/pipeline.cfg", fake_pkg/"pipeline.cfg")
    
    cfg_path = resources.files("omnicart_pipeline") / "pipeline.cfg"
    
    with resources.as_file(cfg_path) as p:
        assert p.exists()