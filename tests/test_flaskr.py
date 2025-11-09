import os
import tempfile
import pytest
import flaskr

@pytest.fixture
def client():
    db_fd, flaskr.app.config['Database'] = tempfile.mkstemp()
    flaskr.app.config['TESTING'] = True
    client = flaskr.app.test_client()

    yield client # test happening

    os.close(db_fd)
    os.unlink(flaskr.app.config['Database'])

def test_empty_db(client):
    """Start with a blank database."""
    rv = client.get('/')
    assert b'no entries here so far' in rv.data


