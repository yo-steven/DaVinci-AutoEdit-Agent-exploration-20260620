import json
import unittest
from unittest.mock import patch, MagicMock

class TestCheckSetup(unittest.TestCase):
    @patch('skills.davinci-autoedit-agent.scripts.check_setup.shutil.which')
    @patch('skills.davinci-autoedit-agent.scripts.check_setup.os.getenv')
    def test_ffmpeg_missing(self, mock_getenv, mock_which):
        mock_which.side_effect = lambda x: None if x == 'ffmpeg' else '/usr/bin/ffprobe'
        mock_getenv.return_value = ''
        from skills.davinci-autoedit-agent.scripts.check_setup import main
        # main prints and returns exit code; we can capture stdout via redirect
        # or we can check the return value directly if we refactor.
        # Since we cannot modify, we'll use a context manager to capture stdout.
        import io
        import sys
        captured_output = io.StringIO()
        sys.stdout = captured_output
        ret = main()
        sys.stdout = sys.__stdout__
        self.assertEqual(ret, 1)
        output = json.loads(captured_output.getvalue())
        self.assertFalse(output['ffmpeg'])

    @patch('skills.davinci-autoedit-agent.scripts.check_setup.shutil.which')
    @patch('skills.davinci-autoedit-agent.scripts.check_setup.os.getenv')
    def test_both_present(self, mock_getenv, mock_which):
        mock_which.side_effect = lambda x: '/usr/bin/' + x if x in ['ffmpeg','ffprobe'] else None
        mock_getenv.return_value = ''
        from skills.davinci-autoedit-agent.scripts.check_setup import main
        import io
        import sys
        captured_output = io.StringIO()
        sys.stdout = captured_output
        ret = main()
        sys.stdout = sys.__stdout__
        self.assertEqual(ret, 0)
        output = json.loads(captured_output.getvalue())
        self.assertTrue(output['ffmpeg'])
        self.assertTrue(output['ffprobe'])

if __name__ == '__main__':
    unittest.main()
