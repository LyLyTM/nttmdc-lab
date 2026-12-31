import unittest
from fractions import Fraction

import nttmdc_lab as lab


class TestHeadline(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(lab.remaining(lab.AREA_TIME_REDUCTION), Fraction(337, 1000))
        self.assertEqual(lab.remaining(lab.AREA_CYCLE_REDUCTION), Fraction(539, 1000))

    def test_improvement_factors(self):
        self.assertEqual(lab.improvement_factor(lab.AREA_TIME_REDUCTION),
                         Fraction(1000, 337))
        self.assertAlmostEqual(float(lab.improvement_factor(lab.AREA_TIME_REDUCTION)),
                               2.967, places=3)
        self.assertAlmostEqual(float(lab.improvement_factor(lab.AREA_CYCLE_REDUCTION)),
                               1.855, places=3)

    def test_rounding_interval(self):
        lo, hi = lab.rounding_interval(663)
        self.assertEqual((lo, hi), (Fraction(673, 2000), Fraction(27, 80)))
        lo, hi = lab.rounding_interval(461)
        self.assertEqual((lo, hi), (Fraction(1077, 2000), Fraction(1079, 2000)))


class TestDecomposition(unittest.TestCase):
    def test_same_area(self):
        cyc, tim = lab.decomposition(Fraction(1))
        self.assertEqual(cyc, Fraction(539, 1000))
        self.assertEqual(tim, Fraction(337, 1000))

    def test_area_explains_all_cycles(self):
        cyc, tim = lab.decomposition(Fraction(539, 1000))
        self.assertEqual(cyc, 1)
        self.assertEqual(tim, Fraction(337, 539))

    def test_larger_area_still_compatible(self):
        cyc, tim = lab.decomposition(Fraction(6, 5))
        self.assertEqual(cyc, Fraction(539, 1200))
        self.assertEqual(tim, Fraction(337, 1200))

    def test_implied_freq_ratio(self):
        self.assertEqual(lab.implied_freq_ratio_same_baseline(), Fraction(539, 337))
        self.assertAlmostEqual(float(lab.implied_freq_ratio_same_baseline()),
                               1.599, places=3)

    def test_twiddle_share_needed(self):
        # Giam nua stream giai thich tron area-cycle (neu cycle khong doi)
        # doi hoi twiddle chiem 92,2% area baseline; voi area-time la 132,6%
        # - vuot 100%, tuc khong the chi nho twiddle.
        self.assertEqual(lab.twiddle_share_needed(Fraction(539, 1000)),
                         Fraction(461, 500))
        self.assertEqual(lab.twiddle_share_needed(Fraction(337, 1000)),
                         Fraction(663, 500))
        self.assertGreater(lab.twiddle_share_needed(Fraction(337, 1000)), 1)


class TestBaselineSelection(unittest.TestCase):
    def test_omitted_prior_erodes_headline(self):
        rem = lab.remaining(lab.AREA_TIME_REDUCTION)
        self.assertEqual(lab.reduction_vs_omitted(rem, Fraction(4, 5)),
                         Fraction(463, 800))  # 57,875% thay vi 66,3%
        self.assertEqual(lab.reduction_vs_omitted(rem, rem), 0)

    def test_omitted_prior_can_flip_area_cycle(self):
        rem = lab.remaining(lab.AREA_CYCLE_REDUCTION)
        self.assertLess(lab.reduction_vs_omitted(rem, Fraction(1, 2)), 0)


class TestCoresAndScale(unittest.TestCase):
    def test_mean_freq_bounds(self):
        lo, hi = lab.mean_freq_bounds()
        self.assertEqual(lo, Fraction(2650, 9))
        self.assertEqual(hi, Fraction(3875, 9))

    def test_freq_spread(self):
        self.assertEqual(Fraction(lab.FREQ_MAX_MHZ, lab.FREQ_MIN_MHZ),
                         Fraction(18, 11))

    def test_transform_time_conditional(self):
        self.assertEqual(lab.transform_time_us(275), Fraction(16384, 275))
        self.assertAlmostEqual(float(lab.transform_time_us(275)), 59.58, places=2)
        self.assertAlmostEqual(float(lab.transform_time_us(450)), 36.41, places=2)

    def test_throughput_conditional(self):
        self.assertEqual(lab.throughput_gpoints(275), Fraction(11, 5))
        self.assertEqual(lab.throughput_gpoints(450), Fraction(18, 5))

    def test_exhaustive_scale_gap(self):
        # Kiem tra exhaustive toi 64=2^6 diem; headline N=2^17 lon gap 2048 lan.
        self.assertEqual(lab.N // lab.EXHAUSTIVE_MAX_POINTS, 2048)

    def test_storage_scale(self):
        # Neu tong FIFO co N tu 60-bit: 7.864,32 kbit; 1% cua N la 78,6432 kbit.
        self.assertEqual(lab.storage_kbit(lab.N), Fraction(196608, 25))
        self.assertAlmostEqual(float(lab.storage_kbit(Fraction(lab.N, 100))),
                               78.64, places=2)


if __name__ == "__main__":
    unittest.main()
