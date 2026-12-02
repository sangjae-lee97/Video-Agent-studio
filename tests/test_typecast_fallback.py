import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
import wave

from scripts import typecast_compose as compose


class TypecastKeysTest(unittest.TestCase):
    def test_request_order_and_duplicate_protection(self):
        audio = io.BytesIO()
        with wave.open(audio, 'wb') as wav:
            wav.setparams((1, 2, 8000, 0, 'NONE', ''))
            wav.writeframes(bytes(16))
        for fallback, outcomes, expected_keys, keep_marker in [
            ('second', [200], ['first'], True),
            ('second', [402, 200], ['first', 'second'], True),
            ('second', [402, 402], ['first', 'second'], False),
            ('', [402], ['first'], False),
            ('first', [402], ['first'], False),
            ('second', [401], ['first'], True),
            ('second', [429], ['first'], True),
            ('second', [500], ['first'], True),
            ('second', [402, 'timeout'], ['first', 'second'], True),
        ]:
            with self.subTest(outcomes=outcomes, fallback=fallback), TemporaryDirectory() as folder:
                root = Path(folder)
                (root / '.env').write_text(f'TYPECAST_API_KEY_FALLBACK={fallback}\nTYPECAST_API_KEY=first\n')
                payload = b'{"segments":[{"type":"tts","output":{},"text":"demo"}]}'
                (root / 'request.json').write_bytes(payload)
                replies = []
                for code in outcomes:
                    if code == 200:
                        replies.append(io.BytesIO(audio.getvalue()))
                    elif code == 'timeout':
                        replies.append(TimeoutError())
                    else:
                        replies.append(HTTPError(compose.API, code, '', {}, None))
                with patch.object(compose, 'ROOT', root), patch.object(compose, 'urlopen', side_effect=replies) as send:
                    if outcomes[-1] == 200:
                        compose.synth(root)
                        report = json.loads((root / 'report.json').read_text())
                        self.assertEqual(report['synthesis_requests'], len(outcomes))
                    else:
                        with self.assertRaises(SystemExit):
                            compose.synth(root)
                    if keep_marker:
                        with self.assertRaises(SystemExit):
                            compose.synth(root)
                    requests = [call.args[0] for call in send.call_args_list]
                    self.assertEqual([req.get_header('X-api-key') for req in requests], expected_keys)
                    self.assertTrue(all(req.data == payload for req in requests))
                    self.assertEqual((root / 'request-started.json').exists(), keep_marker)
