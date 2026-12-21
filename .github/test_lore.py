import unittest
from lore_reviews import threads


def mail(msg_id, flags, body="Reviewed-by: Siratul Islam <email@sirat.me>"):
    return f"""From mboxrd@z Thu Jan  1 00:00:00 1970
From: Siratul Islam <siratul.islam@linux.dev>
Subject: Re: [PATCH {flags}] test
Message-ID: <{msg_id}@test>
References: <root@test> <parent-{msg_id}@test>
Date: Wed, 16 Dec 2026 16:41:11 +0000

{body}
""".encode()


class Coverage(unittest.TestCase):
    def test_cover_and_individual(self):
        data = mail(1, "0/3") + mail(2, "2/3") + mail(3, "0/3")
        self.assertEqual(list(threads(data + data)), [("1@test", True, 3)])

    def test_versions(self):
        data = mail(1, "06/15") + mail(2, "07/15") + mail(3, "7/15") + mail(4, "v2 0/12")
        self.assertEqual(list(threads(data)), [("1@test", True, 14)])

    def test_discussion(self):
        data = mail(1, "0/3", "> Reviewed-by: Siratul Islam <email@sirat.me>")
        data += mail(2, "1/3").replace(b"Re: ", b"")
        self.assertEqual(list(threads(data)), [("1@test", False, 0)])
        self.assertEqual(list(threads(data + mail(3, "v2"))), [("3@test", True, 1)])


if __name__ == "__main__":
    unittest.main()
