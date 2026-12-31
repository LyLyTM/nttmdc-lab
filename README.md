# nttmdc-lab

Census kiểm chứng các tuyên bố trong abstract của **Minimum-FIFO
Scheduling and Shared Twiddle Generation in MDC NTTs** (Li, Wang,
Yang — arXiv:2612.45286, nộp 28/12/2026).

Abstract tuyên bố: thuật toán lập lịch cho NTT radix-2 multipath
delay commutator (MDC) tối đa hóa chia sẻ twiddle ở mức FIFO nội bộ
tối thiểu; với NTT 8 đường, N = 2^17, bit-reversed vào/ra, bốn stage
cuối chỉ cần **8 twiddle stream** tổng cộng thay vì tới 16; kiểm tra
exhaustive **682.552 cặp giao diện** tới 64 điểm; chín lõi FPGA 60-bit
đạt **275–450 MHz** sau routing; tại N = 2^17, lõi 8 đường giảm
**area-time 66,3%** và **area-cycle 46,1%** so với kết quả trước tốt
nhất được liệt kê cho từng metric ở kích thước này.

Abstract không in: area/time/cycle tuyệt đối ở bất kỳ phía nào, tên
và giá trị baseline của từng metric, tần số riêng của lõi 2^17,
LUT/DSP/BRAM, thiết bị FPGA, throughput/latency/initiation interval,
tổng độ sâu FIFO tối thiểu là bao nhiêu từ, hay công suất. Lab này
không chạy hệ gốc; nó tính chính xác (bằng `Fraction`, thư viện
chuẩn thuần) những gì các con số trên cho phép và không cho phép kết
luận.

## Phát hiện chính

1. **Headline là hai tỉ số với hai mẫu số khác nhau.** Area-time còn
   33,7% (baseline/mới = 2,967×), area-cycle còn 53,9% (1,855×) —
   nhưng baseline là "kết quả trước tốt nhất được liệt kê **cho từng
   metric**", nên hai mẫu số có thể thuộc hai thiết kế khác nhau.
   Hệ quả hai mặt: so với bất kỳ một prior đơn lẻ nào, một metric đạt
   đúng headline còn metric kia giảm *ít nhất* headline; nhưng mọi
   phép phân rã area/cycle/tần số gộp hai con số lại đều vô hiệu nếu
   hai baseline khác nhau. Tên baseline không in nên không kiểm tra
   được chúng có trùng nhau hay không.
2. **Phân rã có điều kiện cho thấy headline không nói area giảm.**
   Nếu giả định chung một baseline: area không đổi thì cycle còn
   53,9% và time còn 33,7%, suy ra tần số cao hơn baseline 1,599×.
   Area ratio 0,539 thì cycle không đổi chút nào (toàn bộ gain là
   area + tần số); area ratio 1,2 — lõi mới *lớn hơn* baseline 20% —
   vẫn tương thích cả hai headline nhờ cycle còn 44,9%. Làm tròn
   0,1 điểm % cho phần còn lại area-time trong [33,65%; 33,75%),
   area-cycle trong [53,85%; 53,95%).
3. **Giảm nửa twiddle stream không tự giải thích được headline.**
   16 → 8 stream ở bốn stage cuối tiết kiệm đúng một nửa chi phí
   sinh twiddle. Nếu sinh twiddle chiếm 10/20/30% area baseline,
   tiết kiệm tổng area chỉ 5/10/15%. Để một mình nó giải thích area
   ratio 0,539 (khi cycle không đổi) cần twiddle chiếm 92,2% area
   baseline; giải thích 0,337 cần 132,6% — vượt 100%, tức bất khả.
   Phần gain còn lại phải đến từ FIFO/lịch trình/tần số hoặc khác
   biệt kiến trúc với baseline, và abstract không phân rã.
4. **"Best listed" là mẫu số do tác giả chọn.** Nếu tồn tại prior
   không được liệt kê tốt hơn baseline đã liệt kê 20% (hệ số 0,8),
   mức giảm area-time tụt từ 66,3% xuống 57,9%, area-cycle từ 46,1%
   xuống 32,6%. Prior bị bỏ sót tốt hơn 50% thì area-cycle thành
   *tệ hơn* 7,8%. Danh sách prior và tiêu chí liệt kê không có trong
   abstract.
5. **Tần số của chính lõi headline không được in.** Chín lõi trải
   275–450 MHz (tỉ số 1,636×); mean của chín lõi chỉ bị chặn trong
   [294,4; 430,6] MHz. Lõi 2^17 tám đường nằm ở đâu trong khoảng
   không nói — mà area-time phụ thuộc trực tiếp vào nó. Có điều
   kiện: nếu lõi nhận 8 điểm/chu kỳ bền vững (abstract không in
   initiation interval), một NTT 131.072 điểm tốn 16.384 chu kỳ =
   59,58 µs tại 275 MHz hay 36,41 µs tại 450 MHz, throughput
   2,2–3,6 G điểm/s. Latency pipeline và II thật không suy ra được.
6. **Exhaustive tới 64 điểm không kiểm chứng lõi 2^17.** 682.552 cặp
   giao diện ở tối đa 64 = 2^6 điểm (6 stage); headline ở 2^17 điểm
   lớn gấp 2.048 lần với 17 stage. Mẫu số bao phủ (tổng số cặp khả
   thi) không in, nên tỉ lệ bao phủ không tính được từ abstract.
   Thuật toán dựng layout O(log² N) tại N = 2^17 là 289 đơn vị —
   không đáng kể cạnh synthesis/place-and-route, và thời gian dựng
   tuyệt đối không được báo cáo.
7. **"FIFO tối thiểu" không kèm con số tối thiểu.** Tổng độ sâu FIFO
   (từ 60-bit) không in: nếu bằng N từ thì là 7.864,32 kbit, mỗi
   1% của N là 78,64 kbit — chênh lệch BRAM giữa các lịch trình
   không neo được. Tương tự 60-bit không kèm modulus, và area không
   tách LUT/DSP/BRAM nên "area" trong hai tích số là đơn vị gì
   (LUT? mm²? tổng có trọng số?) không rõ từ abstract.

## Chạy

```bash
python3 -m unittest   # 16 test
python3 benchmark.py  # 6 bảng census
```

## English summary

A claim census of arXiv:2612.45286 (minimum-FIFO scheduling and
shared twiddle generation in MDC NTTs). Exact `Fraction` arithmetic
shows the −66.3% area-time and −46.1% area-cycle headlines use
per-metric best-listed baselines, so they cannot be jointly
decomposed into area/cycle/frequency gains (under a same-baseline
assumption they would imply a 1.599× clock, and are even compatible
with a 20% larger core); halving twiddle streams 16→8 cannot alone
explain the area ratios (it would require twiddle generation to be
92.2–132.6% of baseline area); an unlisted prior 20% better than the
listed baseline would cut the headlines to 57.9%/32.6%; and with no
absolute area/time/cycles, baseline names, per-core frequency for
the 2^17 core, or total FIFO depth in the abstract, the remaining
claims cannot be anchored.
