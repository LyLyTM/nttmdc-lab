"""Census chinh xac cac tuyen bo trong abstract arXiv:2612.45286.

Minimum-FIFO Scheduling and Shared Twiddle Generation in MDC NTTs
(Li, Wang, Yang - nop 28/12/2026).

Abstract in: NTT 8 duong N=2^17 bit-reversed vao/ra, 4 stage cuoi can
8 twiddle stream tong cong (so voi toi da 16); kiem tra exhaustive
682.552 cap giao dien toi 64 diem; chin loi FPGA 60-bit dat
275-450 MHz sau routing; tai N=2^17 loi 8 duong giam area-time
66,3% va area-cycle 46,1% so voi ket qua truoc tot nhat duoc liet ke
cho tung metric o kich thuoc nay.

Abstract khong in: area/time/cycle tuyet doi, ten va gia tri baseline
tung metric, tan so rieng cua loi 2^17, LUT/DSP/BRAM, thiet bi FPGA,
throughput/latency, tong do sau FIFO, cong suat. Module nay chi tinh
chinh xac bang Fraction nhung gi cac con so tren cho phep ket luan.
"""
from fractions import Fraction

N = 2 ** 17
PATHS = 8
WORD_BITS = 60
AREA_TIME_REDUCTION = Fraction(663, 1000)   # 66,3%
AREA_CYCLE_REDUCTION = Fraction(461, 1000)  # 46,1%
FREQ_MIN_MHZ = 275
FREQ_MAX_MHZ = 450
CORES = 9
EXHAUSTIVE_PAIRS = 682_552
EXHAUSTIVE_MAX_POINTS = 64


def remaining(reduction):
    """Phan con lai sau khi giam `reduction` (Fraction)."""
    return 1 - reduction


def improvement_factor(reduction):
    """Ti so baseline/moi suy ra tu muc giam."""
    return 1 / remaining(reduction)


def decomposition(area_ratio):
    """Neu area moi/baseline = area_ratio thi cycle va time ratio la bao nhieu.

    Chi dung duoc khi hai metric chung mot baseline - abstract noi
    baseline la ket qua tot nhat duoc liet ke cho TUNG metric, nen
    day la phep phan ra co dieu kien, khong phai ket luan truc tiep.
    """
    return (remaining(AREA_CYCLE_REDUCTION) / area_ratio,
            remaining(AREA_TIME_REDUCTION) / area_ratio)


def implied_freq_ratio_same_baseline():
    """Neu chung baseline: time=cycle/freq nen freq moi/baseline = ..."""
    return remaining(AREA_CYCLE_REDUCTION) / remaining(AREA_TIME_REDUCTION)


def twiddle_share_needed(area_ratio):
    """Ti trong area baseline ma twiddle generation phai chiem de viec
    giam mot nua so stream (16->8) mot minh giai thich area_ratio."""
    return 2 * (1 - area_ratio)


def reduction_vs_omitted(rem, omitted_factor):
    """Muc giam neu ton tai prior khong duoc liet ke tot hon baseline
    da liet ke theo he so omitted_factor (<1 la tot hon)."""
    return 1 - rem / omitted_factor


def mean_freq_bounds():
    """Mean tan so 9 loi chi biet min/max: 8 loi o mot dau, 1 loi o dau kia."""
    lo = Fraction((CORES - 1) * FREQ_MIN_MHZ + FREQ_MAX_MHZ, CORES)
    hi = Fraction((CORES - 1) * FREQ_MAX_MHZ + FREQ_MIN_MHZ, CORES)
    return lo, hi


def transform_time_us(freq_mhz, points_per_cycle=PATHS):
    """Thoi gian mot NTT neu pipeline nhan points_per_cycle diem/chu ky.

    Abstract khong in initiation interval/latency nen day la gia dinh
    co dieu kien: 8 duong khong tu no bao dam 8 diem/chu ky ben vung.
    """
    cycles = Fraction(N, points_per_cycle)
    return cycles / freq_mhz  # chu ky / (MHz) = micro giay


def throughput_gpoints(freq_mhz, points_per_cycle=PATHS):
    return Fraction(points_per_cycle * freq_mhz, 1000)


def rounding_interval(reduction_pct_tenths):
    """Khoang phan con lai khi % duoc lam tron den 0,1 diem phan tram.

    reduction_pct_tenths: vi du 663 cho 66,3%.
    """
    centre = Fraction(reduction_pct_tenths, 1000)
    half = Fraction(1, 2000)
    return 1 - centre - half, 1 - centre + half


def storage_kbit(words):
    """Dung luong FIFO theo kbit neu tong do sau la `words` tu 60-bit."""
    return Fraction(words * WORD_BITS, 1000)
