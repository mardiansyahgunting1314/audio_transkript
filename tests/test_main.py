import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "code"))

from main import (  # noqa: E402
    ExtractiveSummarizer,
    Segment,
    TranscriptionJob,
    format_timestamp,
)


class SummarizerTest(unittest.TestCase):
    def test_timestamp(self):
        self.assertEqual(format_timestamp(65000), "01:05")
        self.assertEqual(format_timestamp(3661000), "1:01:01")

    def test_long_passage_is_cut(self):
        passages = ExtractiveSummarizer.split_passages("kata " * 60)
        self.assertEqual([len(p.split()) for p in passages], [25, 25, 10])

    def test_summary_is_chronological_and_limited(self):
        text = "proyek anggaran jadwal tim target laporan risiko biaya selesai."
        segments = [Segment(i * 45000, (i + 1) * 45000, text) for i in range(4)]
        summary, terms = ExtractiveSummarizer(points=2).summarize(segments)
        self.assertEqual([s.start_ms for s, _ in summary], [0, 90000])
        self.assertIn(("proyek", 4), terms)

    def test_no_speech(self):
        self.assertEqual(ExtractiveSummarizer().summarize([Segment(0, 1, None)]), ([], []))


@mock.patch("builtins.print")
class TranscriptionJobTest(unittest.TestCase):
    def setUp(self):
        self.transcriber = mock.Mock()
        self.summarizer = mock.Mock()
        self.summarizer.summarize.return_value = ([], [])
        self.writer = mock.Mock()
        self.job = TranscriptionJob(self.transcriber, self.summarizer, self.writer)

    def test_no_text_writes_nothing(self, _print):
        self.transcriber.transcribe.return_value = [Segment(0, 1, None)]
        self.assertFalse(self.job.process_file("a.wav", "a.docx"))
        self.writer.write.assert_not_called()

    def test_batch_skips_existing_output(self, _print):
        with tempfile.TemporaryDirectory() as root:
            for name in ("a.wav", "b.mp3", "a.docx"):
                open(os.path.join(root, name), "w").close()
            self.transcriber.transcribe.return_value = [Segment(0, 1, "halo")]
            self.assertEqual(self.job.run_batch(root, root), 0)
        self.writer.write.assert_called_once()


if __name__ == "__main__":
    unittest.main()
