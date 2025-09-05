from utils import getSecretWord,getScreenCenter,isLetterInSecretWord

def test_getSecretWordFail():
    assert getSecretWord('basicss')
    

def test_getSecretWord():
    assert getSecretWord('basic')
    
    
def test_getScreenCenter():
    assert getScreenCenter(1000) == 500
    

def test_isLetterInSecretWord():
    return isLetterInSecretWord("x","hangman")