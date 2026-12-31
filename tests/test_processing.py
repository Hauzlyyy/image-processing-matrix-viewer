import csv
import unittest
from pathlib import Path

import numpy as np

from modules import image_processor as ip
from modules.image_loader import ImageLoadError, load_image
from modules.matrix_converter import to_csv


class ProcessingTests(unittest.TestCase):
    def test_example_formats_keep_resolution(self):
        folder = Path(__file__).resolve().parents[1] / "assets" / "contoh"
        for name in ("gambar1.jpg", "gambar2.png", "gambar3.bmp"):
            with self.subTest(name=name):
                image = load_image((folder / name).read_bytes(), name)
                size = image["raw"].shape[:2]
                self.assertEqual(ip.to_gray8(image).shape, size)
                self.assertEqual(ip.to_rgb16(image).shape, (*size, 3))

    def test_invalid_uploads(self):
        for data, name in [(b"", "empty.png"), (b"broken", "bad.jpg"), (b"x", "file.txt")]:
            with self.subTest(name=name), self.assertRaises(ImageLoadError):
                load_image(data, name)

    def test_manual_threshold_and_gray_scaling(self):
        gray = np.array([[0, 127, 128, 255]], dtype=np.uint8)
        image = load_image(ip.encode_png(gray), "gray.png")
        binary, threshold = ip.to_binary(image, threshold=127)
        self.assertEqual(threshold, 127)
        np.testing.assert_array_equal(binary, [[0, 0, 255, 255]])
        np.testing.assert_array_equal(ip.to_gray16(image), [[0, 32639, 32896, 65535]])

    def test_rgb16_png_round_trip(self):
        pixels = np.array([[[1, 32768, 65535], [301, 7, 0]]], dtype=np.uint16)
        image = load_image(ip.encode_png(pixels), "rgb.png")
        self.assertEqual(image["bit_depth"], 16)
        np.testing.assert_array_equal(ip.to_rgb16(image), pixels)

    def test_csv_coordinates_and_channels(self):
        pixels = np.arange(12, dtype=np.uint8).reshape(2, 2, 3)
        rows = list(csv.reader(to_csv(pixels).decode().splitlines()))
        self.assertEqual(rows[0], ["y", "x", "R", "G", "B"])
        self.assertEqual(rows[2], ["0", "1", "3", "4", "5"])
        self.assertEqual(rows[3], ["1", "0", "6", "7", "8"])
        self.assertEqual(to_csv(pixels[:, :, 0]).decode().splitlines(), ["0,3", "6,9"])
