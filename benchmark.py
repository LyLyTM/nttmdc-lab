"""6 bang census cho arXiv:2612.45286. Chay: python3 benchmark.py"""
from fractions import Fraction

import nttmdc_lab as lab


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== Bang 1: headline con lai bao nhieu ==")
for name, red in [("area-time", lab.AREA_TIME_REDUCTION),
                  ("area-cycle", lab.AREA_CYCLE_REDUCTION)]:
    print(f"{name}: giam {pct(red)}, con lai {pct(lab.remaining(red))}, "
          f"baseline/moi = {float(lab.improvement_factor(red)):.3f}x")

print("\n== Bang 2: phan ra co dieu kien (gia dinh chung mot baseline) ==")
print("area ratio | cycle ratio | time ratio")
for a in [Fraction(6, 5), Fraction(1), Fraction(9, 10), Fraction(4, 5),
          Fraction(7, 10), Fraction(539, 1000), Fraction(337, 1000)]:
    cyc, tim = lab.decomposition(a)
    print(f"{float(a):.3f}      | {float(cyc):.4f}      | {float(tim):.4f}")
print(f"tan so suy ra (chung baseline): "
      f"{float(lab.implied_freq_ratio_same_baseline()):.3f}x baseline")

print("\n== Bang 3: twiddle 16->8 stream giai thich duoc bao nhieu area ==")
for share in [Fraction(1, 10), Fraction(1, 5), Fraction(3, 10), Fraction(1, 2)]:
    print(f"twiddle chiem {pct(share)} area baseline -> giam nua stream "
          f"tiet kiem {pct(share / 2)} tong area")
print(f"de mot minh giai thich area ratio 0,539 can ti trong "
      f"{pct(lab.twiddle_share_needed(Fraction(539, 1000)))}; "
      f"0,337 can {pct(lab.twiddle_share_needed(Fraction(337, 1000)))} (>100%)")

print("\n== Bang 4: prior tot hon khong duoc liet ke lam headline con bao nhieu ==")
for f in [Fraction(9, 10), Fraction(4, 5), Fraction(7, 10), Fraction(1, 2)]:
    at = lab.reduction_vs_omitted(lab.remaining(lab.AREA_TIME_REDUCTION), f)
    ac = lab.reduction_vs_omitted(lab.remaining(lab.AREA_CYCLE_REDUCTION), f)
    print(f"prior bi bo sot tot hon baseline liet ke x{float(f):.1f}: "
          f"area-time giam {pct(at)}, area-cycle giam {pct(ac)}")

print("\n== Bang 5: chin loi 275-450 MHz, loi 2^17 o dau khong in ==")
lo, hi = lab.mean_freq_bounds()
print(f"ti so max/min = {float(Fraction(450, 275)):.3f}x; "
      f"mean 9 loi chi chan trong [{float(lo):.1f}, {float(hi):.1f}] MHz")
for f in (275, 450):
    print(f"neu loi 2^17 chay {f} MHz va nhan 8 diem/chu ky: "
          f"{float(lab.transform_time_us(f)):.2f} us/NTT, "
          f"{float(lab.throughput_gpoints(f)):.1f} G diem/s (co dieu kien)")

print("\n== Bang 6: quy mo kiem chung va luu tru ==")
print(f"exhaustive {lab.EXHAUSTIVE_PAIRS:,} cap toi {lab.EXHAUSTIVE_MAX_POINTS} diem "
      f"(2^6, 6 stage); headline N=2^17 lon gap "
      f"{lab.N // lab.EXHAUSTIVE_MAX_POINTS} lan, 17 stage")
print(f"tong FIFO khong in: neu bang N tu 60-bit la "
      f"{float(lab.storage_kbit(lab.N)):,.2f} kbit; moi 1% cua N la "
      f"{float(lab.storage_kbit(Fraction(lab.N, 100))):.2f} kbit")
print(f"thuat toan dung layout O(log^2 N): log2(N)=17, 17^2=289 don vi")
