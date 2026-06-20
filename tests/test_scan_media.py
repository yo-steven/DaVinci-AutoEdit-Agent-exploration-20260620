import json
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock, mock_open

class TestScanMedia(unittest.TestCase):
    @patch('skills.davinci-autoedit-agent.scripts.scan_media.subprocess.run')
    @patch('skills.davinci-autoedit-agent.scripts.scan_media.Path.stat')
    @patch('skills.davinci-autoedit-agent.scripts.scan_media.Path.exists')
    @patch('skills.davinci-autoedit-agent.scripts.scan_media.Path.is_file')
    @patch('skills.davinci-autoedit-agent.scripts.scan_media.Path.is_dir')
    def test_collect_video(self, mock_is_dir, mock_is_file, mock_exists, mock_stat, mock_subprocess):
        # Setup mocks
        mock_is_file.return_value = True
        mock_is_dir.return_value = False
        mock_exists.return_value = True
        mock_stat.return_value.st_size = 1000
        # Simulate ffprobe output
        mock_subprocess.return_value = MagicMock(returncode=0, stdout='{"format":{"duration":"10.0"}}', stderr='')
        # We'll test by directly calling collect with a list of paths
        from skills.davinci-autoedit-agent.scripts.scan_media import collect
        test_path = Path('/test/video.mp4')
        with patch('skills.davinci-autoedit-agent.scripts.scan_media.Path.suffix', '.mp4'):
            result = collect([test_path])
        self.assertIn(test_path.resolve(), result)

if __name__ == '__main__':
    unittest.main()
