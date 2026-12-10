import unittest
from consent_audit import analyze

class UtilityTests(unittest.TestCase):
    def test_valid(self):
        result = analyze([{'seq': 1, 'subject': 'subject-1', 'channel': 'email', 'event': 'grant'}, {'seq': 2, 'subject': 'subject-1', 'channel': 'email', 'event': 'send'}])
        self.assertEqual({k: result[k] for k in ['unauthorized_send_sequences', 'sends']}, {'unauthorized_send_sequences': [], 'sends': 1})

    def test_missing(self):
        result = analyze([{'seq': 1, 'subject': 'subject-1', 'channel': 'email', 'event': 'send'}])
        self.assertEqual({k: result[k] for k in ['unauthorized_send_sequences']}, {'unauthorized_send_sequences': [1]})

    def test_withdraw(self):
        result = analyze([{'seq': 1, 'subject': 'subject-1', 'channel': 'email', 'event': 'grant'}, {'seq': 2, 'subject': 'subject-1', 'channel': 'email', 'event': 'withdraw'}, {'seq': 3, 'subject': 'subject-1', 'channel': 'email', 'event': 'send'}])
        self.assertEqual({k: result[k] for k in ['unauthorized_send_sequences', 'active_consent_pairs']}, {'unauthorized_send_sequences': [3], 'active_consent_pairs': 0})

    def test_channel(self):
        result = analyze([{'seq': 1, 'subject': 'subject-1', 'channel': 'email', 'event': 'grant'}, {'seq': 2, 'subject': 'subject-1', 'channel': 'sms', 'event': 'send'}])
        self.assertEqual({k: result[k] for k in ['unauthorized_send_sequences']}, {'unauthorized_send_sequences': [2]})

    def test_subject(self):
        result = analyze([{'seq': 1, 'subject': 'subject-1', 'channel': 'email', 'event': 'grant'}, {'seq': 2, 'subject': 'subject-2', 'channel': 'email', 'event': 'send'}])
        self.assertEqual({k: result[k] for k in ['unauthorized_send_sequences']}, {'unauthorized_send_sequences': [2]})

    def test_regrant(self):
        result = analyze([{'seq': 1, 'subject': 'subject-1', 'channel': 'email', 'event': 'grant'}, {'seq': 2, 'subject': 'subject-1', 'channel': 'email', 'event': 'withdraw'}, {'seq': 3, 'subject': 'subject-1', 'channel': 'email', 'event': 'grant'}, {'seq': 4, 'subject': 'subject-1', 'channel': 'email', 'event': 'send'}])
        self.assertEqual({k: result[k] for k in ['unauthorized_send_sequences', 'active_consent_pairs']}, {'unauthorized_send_sequences': [], 'active_consent_pairs': 1})

    def test_empty(self):
        result = analyze([])
        self.assertEqual({k: result[k] for k in ['events']}, {'events': 0})

    def test_out_of_order(self):
        with self.assertRaises(ValueError):
            analyze([{'seq': 2, 'subject': 'subject-1', 'channel': 'email', 'event': 'grant'}, {'seq': 1, 'subject': 'subject-1', 'channel': 'email', 'event': 'send'}])

    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            analyze([{'seq': 1, 'subject': 'person', 'channel': 'email', 'event': 'send'}])

    def test_bad_event(self):
        with self.assertRaises(ValueError):
            analyze([{'seq': 1, 'subject': 'subject-1', 'channel': 'email', 'event': 'other'}])

    def test_boolean_seq(self):
        with self.assertRaises(ValueError):
            analyze([{'seq': True, 'subject': 'subject-1', 'channel': 'email', 'event': 'send'}])

