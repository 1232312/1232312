import unittest
import json
from main import app

class StoryGeneratorTestCase(unittest.TestCase):

    def setUp(self):
        """Set up a test client for the app."""
        self.app = app.test_client()
        self.app.testing = True

    def test_generate_story_success(self):
        """Test the /api/generate endpoint with a valid prompt."""
        # Payload to send
        payload = {"prompt": "Test prompt"}

        # Send POST request
        response = self.app.post('/api/generate',
                                 data=json.dumps(payload),
                                 content_type='application/json')

        # Check status code
        self.assertEqual(response.status_code, 200)

        # Check content type
        self.assertEqual(response.content_type, 'application/json')

        # Parse the JSON data
        data = json.loads(response.get_data(as_text=True))

        # Check for expected keys in the response
        self.assertIn('title', data)
        self.assertIn('plot', data)
        self.assertIn('characters', data)
        self.assertIn('lore', data)

        # Check that the title reflects the prompt
        self.assertIn(payload['prompt'], data['title'])

    def test_generate_story_no_prompt(self):
        """Test the /api/generate endpoint without a prompt."""
        # Send POST request with empty payload
        response = self.app.post('/api/generate',
                                 data=json.dumps({}),
                                 content_type='application/json')

        # Check status code for bad request
        self.assertEqual(response.status_code, 400)

        # Parse the JSON data
        data = json.loads(response.get_data(as_text=True))

        # Check for the error message
        self.assertIn('error', data)
        self.assertEqual(data['error'], 'Prompt is required')

    def test_index_route(self):
        """Test the index route ('/') to ensure it returns the HTML page."""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'AI Story Generator', response.data)

if __name__ == '__main__':
    unittest.main()
