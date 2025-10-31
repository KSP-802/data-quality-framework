import os, glob

def test_data_dir_exists():
    assert os.path.isdir("data")

def test_src_dir_exists():
    assert os.path.isdir("src")

def test_outputs_dir_exists():
    assert os.path.isdir("outputs")
