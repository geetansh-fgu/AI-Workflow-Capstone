import pytest,os
@pytest.fixture(scope='session',autouse=True)
def e(tmp_path_factory):os.environ['MODEL_DIR']=str(tmp_path_factory.mktemp('m'));os.environ['TEST_MODE']='1'
