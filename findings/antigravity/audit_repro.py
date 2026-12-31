"""Independent first-principles recalculation and sensitivity audit for
claude-fingerprinting-research (Google Antigravity contributor audit).

Zero external dependencies; Python 3.10+.
"""
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import combinations
from pathlib import Path


def r2(val: D) -> str:
    return str(val.quantize(D("0.01"), rounding=ROUND_HALF_UP))


def r4(val: D) -> str:
    return str(val.quantize(D("0.0001"), rounding=ROUND_HALF_UP))


def union(web: D, mobile: D, overlap: D) -> D:
    if not D("0") <= overlap <= D("1"):
        raise ValueError(f"overlap out of bounds: {overlap}")
    if mobile * overlap > web:
        raise ValueError(f"Impossible intersection: {mobile}*{overlap} > {web}")
    return web + mobile * (D("1") - overlap)


def desktop_intersection_bounds(d: D, u: D, s: D) -> tuple[D, D]:
    """Return feasible intersection bounds [max(0, U+S-D), min(U, S)] for two
    subsets U (Umber Finch) and S (Desktop Sift) of a shared eligible desktop
    population D. Rejects impossible inputs instead of clipping.
    """
    if d < D("0") or u < D("0") or s < D("0"):
        raise ValueError(f"Negative population/component input: D={d}, U={u}, S={s}")
    if u > d or s > d:
        raise ValueError(f"Component exceeds shared eligible population D={d}: U={u}, S={s}")
    i_min = max(D("0"), u + s - d)
    i_max = min(u, s)
    return i_min, i_max


def desktop_union(d: D, u: D, s: D, intersection: D) -> D:
    """Compute U + S - I for a shared eligible desktop population D, validating
    max(0, U + S - D) <= I <= min(U, S) and max(U, S) <= union <= min(D, U + S).
    """
    i_min, i_max = desktop_intersection_bounds(d, u, s)
    if intersection < i_min or intersection > i_max:
        raise ValueError(
            f"Invalid intersection I={intersection}: must satisfy {i_min} <= I <= {i_max}"
        )
    result = u + s - intersection
    low_bound = max(u, s)
    high_bound = min(d, u + s)
    if not (low_bound <= result <= high_bound):
        raise ValueError(f"Union {result} violates bounds [{low_bound}, {high_bound}]")
    return result


def desktop_union_by_overlap_share(d: D, u: D, s: D, share_of_smaller: D) -> D:
    """Compute U + S - I where overlap share is expressed as a fraction of the
    smaller component min(U, S) (i.e. denominator = min(U, S), which equals U
    whenever U <= S). Rejects shares that produce I < max(0, U + S - D).
    """
    if not D("0") <= share_of_smaller <= D("1"):
        raise ValueError(f"Overlap share must be in [0, 1], got {share_of_smaller}")
    desktop_intersection_bounds(d, u, s)
    intersection = min(u, s) * share_of_smaller
    return desktop_union(d, u, s, intersection)


def desktop_s2_rows() -> list[dict]:
    """Return corrected S2 (desktop-only Umber Finch + Desktop Sift) scenarios
    for low, moderate, and high desktop bases D, with explicit feasible bounds
    and labeled intersection scenarios (full containment, independence, disjoint).
    """
    specs = [
        ("low", D("15"), D("0.01"), D("0.35")),
        ("moderate", D("30"), D("0.05"), D("0.65")),
        ("high", D("50"), D("0.099"), D("0.90")),
    ]
    out = []
    for label, d, u_rate, s_rate in specs:
        u = d * u_rate
        s = d * s_rate
        i_min, i_max = desktop_intersection_bounds(d, u, s)
        i_indep = (u * s) / d if d > D("0") else D("0")
        out.append({
            "case": label,
            "D": d,
            "U": u,
            "S": s,
            "I_min": i_min,
            "I_max": i_max,
            "I_indep": i_indep,
            "union_full_containment": desktop_union(d, u, s, i_max),
            "union_independence": desktop_union(d, u, s, i_indep),
            "union_max_feasible": desktop_union(d, u, s, i_min),
            "disjoint_feasible": i_min == D("0"),
        })
    return out


def compute_s4_hypothetical(
    fps_web: D = D("214.6"),
    fps_mob: D = D("156.0"),
    active_factor: D = D("0.70"),
    web_login: D = D("0.50"),
    mob_login: D = D("0.30"),
    dual_os_dedup: D = D("0.05"),
    overlap: D = D("0.50"),
) -> tuple[D, D, D]:
    """Hypothetical 13-day login-gated Sift competing scenario (S4)."""
    w_s4 = fps_web * active_factor * web_login
    m_s4 = fps_mob * active_factor * (D("1") - dual_os_dedup) * mob_login
    return w_s4, m_s4, union(w_s4, m_s4, overlap)


def load_assumptions(repo_root: Path):
    rows = []
    with (repo_root / "assumptions.csv").open(newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({k: (v if k == "case" else D(v)) for k, v in row.items()})
    return rows


def main():
    repo_root = Path(__file__).resolve().parents[2]
    data = load_assumptions(repo_root)

    print("=== 1. FIRST-PRINCIPLES RECALCULATION OF ASSUMPTIONS.CSV ===")
    for row in data:
        case = row["case"]
        d = row["desktop_M"]
        u = row["umber_rate"]
        s = row["desktop_sift_share"]
        g = row["summit_M"]
        a = row["android_M"]
        i = row["ios_M"]
        k = row["unique_fraction"]
        w = row["web_desktop_sift_M"]
        m = row["mobile_sift_M"]
        p = row["mobile_overlap"]

        umber = d * u
        desk_sift = d * s
        gross_narrow = umber + desk_sift + g + a + i
        narrow = gross_narrow * k
        broad = union(w, m, p)
        broad_50 = union(w, m, D("0.50"))
        mob_sum = a + i
        android_share = a / mob_sum if mob_sum else D("0")
        ios_share = i / mob_sum if mob_sum else D("0")

        print(
            f"{case:6s} | umber={umber} | desk_sift={desk_sift} | gross={gross_narrow} "
            f"| narrow={narrow} ({r2(narrow)}) | broad={broad} ({r2(broad)}) "
            f"| broad@50%={broad_50} ({r2(broad_50)}) "
            f"| A/I split={r4(android_share)}/{r4(ios_share)}"
        )

    print("\n=== 2. FORENSIC INVESTIGATION OF 44.4M DISCREPANCY (RESTRICTIVE MIDDLE) ===")
    mid = data[1]
    comps = {
        "umber": mid["desktop_M"] * mid["umber_rate"],             # 2.97
        "desk_sift": mid["desktop_M"] * mid["desktop_sift_share"], # 19.50
        "summit": mid["summit_M"],                                 # 11.0
        "android": mid["android_M"],                               # 16.4
        "ios": mid["ios_M"],                                       # 13.4
    }
    gross = sum(comps.values())  # 63.27
    k = mid["unique_fraction"]   # 0.65
    exact = gross * k            # 41.1255
    target = D("44.4")
    gap = target - exact         # 3.2745

    print(f"Exact gross = {gross}, exact net (k=0.65) = {exact}, target = {target}, gap = +{gap}")
    print(f"Required k for gross={gross} to hit 44.4: {r4(target / gross)} (delta k = +{r4(target / gross - k)})")
    print(f"Required gross at k=0.65 to hit 44.4: {r4(target / k)} (delta gross = +{r4(target / k - gross)})")
    print(f"With rounded displayed umber=3.0: {(gross + D('0.03')) * k} (gap = +{target - (gross + D('0.03')) * k})")
    print(f"Max shift from +-0.05 rounding on all 5 rows: +-{(D('0.25') * k)}")

    print("\nSubset-discount test (some components NOT multiplied by k=0.65):")
    names = list(comps.keys())
    matches = []
    for r in range(1, len(names)):
        for undiscounted in combinations(names, r):
            undisc_sum = sum(comps[n] for n in undiscounted)
            disc_sum = gross - undisc_sum
            val = undisc_sum + disc_sum * k
            err = val - target
            if abs(err) <= D("1.5"):
                matches.append((abs(err), undiscounted, val, err))
    for _, subset, val, err in sorted(matches):
        print(f"  Undiscounted={subset}: result={val} (err={err:+})")

    for test_k in [D("0.68"), D("0.70"), D("0.7018"), D("0.702"), D("0.75")]:
        print(f"  If k={test_k}: {gross * test_k} (err={gross * test_k - target:+})")

    print("\n=== 3. IMPLIED COVERAGE & DENOMINATOR AUDIT (FIRST PAGE SAGE NOV 2026) ===")
    fps_web = D("214.6")
    fps_mob = D("156.0")
    fps_code = D("16.3")
    fps_dedup = D("338.1")
    fps_wau = D("186.2")
    fps_gross = fps_web + fps_mob + fps_code
    fps_total_overlap = fps_gross - fps_dedup
    print(f"FPS gross = {fps_gross}M, dedup = {fps_dedup}M, implied total overlap = {fps_total_overlap}M")
    print(f"If 100% of Claude Code ({fps_code}M) overlaps Web/Desktop, remaining Web∩Mobile overlap = {fps_total_overlap - fps_code}M ({r4((fps_total_overlap - fps_code)/fps_mob)} of mobile)")
    print(f"If 0% of Claude Code overlaps Mobile/Web, max Web∩Mobile overlap = {fps_total_overlap}M ({r4(fps_total_overlap/fps_mob)} of mobile)")
    print(f"FPS WAU/MAU ratio = {r4(fps_wau / fps_dedup)}")

    for row in data:
        w, m = row["web_desktop_sift_M"], row["mobile_sift_M"]
        print(
            f"Broad {row['case']:6s}: W/FPS_web = {r4(w/fps_web)} ({r2(w/fps_web*100)}%), "
            f"M/FPS_mob = {r4(m/fps_mob)} ({r2(m/fps_mob*100)}%), "
            f"Union vs FPS_dedup(338.1) = {union(w, m, row['mobile_overlap']) - fps_dedup:+}"
        )

    print("\n=== 4. THRESHOLD BOUNDARIES (250M & 300M) ===")
    w_mid, m_mid = mid["web_desktop_sift_M"], mid["mobile_sift_M"]
    for thresh in [D("250"), D("300")]:
        p_crit = D("1") - (thresh - w_mid) / m_mid
        print(f"Broad middle (W={w_mid}, M={m_mid}) crosses {thresh}M at p = {r4(p_crit)} ({r2(p_crit*100)}%)")

    print("\n=== 5. 2D SENSITIVITY: COVERAGE (c_w, c_m) x OVERLAP p (FPS DENOMINATORS) ===")
    print("Using W = 214.6 * c_w, M = 156.0 * (1 - delta) * c_m, illustrative delta=0.05")
    delta = D("0.05")
    cov_pairs = [
        ("Low-auth (40%/20%)", D("0.40"), D("0.20")),
        ("Web-only (92%/0%)", D("0.92"), D("0.00")),
        ("Asymmetric (75%/40%)", D("0.75"), D("0.40")),
        ("Moderate-login (70%/70%)", D("0.70"), D("0.70")),
        ("High-Sift (92%/95%)", D("0.92"), D("0.95")),
        ("Full-FPS (100%/100%)", D("1.00"), D("1.00")),
    ]
    overlaps = [D("0.20"), D("0.35"), D("0.50"), D("0.65"), D("0.80")]
    header = f"{'Coverage':26s} | " + " | ".join(f"p={int(p*100):2d}%" for p in overlaps)
    print(header)
    print("-" * len(header))
    for label, cw, cm in cov_pairs:
        W = fps_web * cw
        M = fps_mob * (D("1") - delta) * cm
        vals = []
        for p in overlaps:
            if M * p > W:
                vals.append("  N/A ")
            else:
                u_val = union(W, M, p)
                vals.append(f"{r2(u_val):>6s}")
        print(f"{label:26s} | " + " | ".join(vals))

    print("\n=== 6. ILLUSTRATIVE DUAL-OS DEDUPLICATION SENSITIVITY (W=197.43, raw M_0=156*0.95=148.20) ===")
    raw_m = fps_mob * D("0.95")  # 148.20
    for d_os in [D("0.00"), D("0.05"), D("0.10"), D("0.15")]:
        m_adj = raw_m * (D("1") - d_os)
        u35 = union(w_mid, m_adj, D("0.35"))
        u50 = union(w_mid, m_adj, D("0.50"))
        u65 = union(w_mid, m_adj, D("0.65"))
        p300 = D("1") - (D("300") - w_mid) / m_adj
        p250 = D("1") - (D("250") - w_mid) / m_adj
        print(
            f"dual_OS={int(d_os*100):2d}% | M_adj={r2(m_adj):>6s} | "
            f"p=35%: {r2(u35):>6s} | p=50%: {r2(u50):>6s} | p=65%: {r2(u65):>6s} | "
            f"p_crit(300M)={r2(p300*100)}% | p_crit(250M)={r2(p250*100)}%"
        )

    print("\n=== 7. CORRECTED S2 DESKTOP-ONLY UNION (U + S - I, max(0, U+S-D) <= I <= min(U, S)) ===")
    s2_rows = desktop_s2_rows()
    for row in s2_rows:
        print(
            f"{row['case']:8s} | D={row['D']} | U={row['U']} | S={row['S']} "
            f"| I_bounds=[{row['I_min']}, {row['I_max']}] "
            f"| full_contain={r2(row['union_full_containment'])} "
            f"| indep={r2(row['union_independence'])} "
            f"| disjoint={r2(row['union_max_feasible'])}"
        )

    print("\n=== 8. COMPETING SCENARIOS SUMMARY ===")
    s1_low, s1_mid, s1_high = D("15") * D("0.01"), D("30") * D("0.05"), D("50") * D("0.099")
    s3_low, s3_mid, s3_high = D("12.188"), D("41.1255"), D("86.8725")
    w_s4, m_s4, s4_mid = compute_s4_hypothetical()
    s5_35, s5_50, s5_65 = D("293.721"), D("271.50"), D("249.279")
    s6_uncapped = union(D("247"), D("175.53"), D("0.20"))
    s6_capped = min(s6_uncapped, fps_dedup)

    print(f"S1 (Modeled Desktop Umber Finch only, <10% rate on hypothetical base): {r2(s1_low)}M – {r2(s1_mid)}M – {r2(s1_high)}M")
    print(
        f"S2 (Corrected Desktop-Only U+S-I feasible ranges):                     "
        f"Low [{r2(s2_rows[0]['union_full_containment'])}, {r2(s2_rows[0]['union_max_feasible'])}]M | "
        f"Mod [{r2(s2_rows[1]['union_full_containment'])}, {r2(s2_rows[1]['union_max_feasible'])}]M | "
        f"High [{r2(s2_rows[2]['union_full_containment'])}, {r2(s2_rows[2]['union_max_feasible'])}]M"
    )
    print(f"S3 (Repo restrictive audited):                                         {r2(s3_low)}M – {r2(s3_mid)}M – {r2(s3_high)}M")
    print(f"S4 (Hypothetical 13-day login-gated Sift, W={r2(w_s4)}, M={r2(m_s4)}, p=50%): {r2(s4_mid)}M")
    print(f"S5 (Repo broad moderate, p=65/50/35%):                                 {r2(s5_65)}M – {r2(s5_50)}M – {r2(s5_35)}M")
    print(f"S6 (Broad high uncapped vs FPS cap 338.1M):                            {r2(s6_uncapped)}M -> capped at {r2(s6_capped)}M (violation +{r2(s6_uncapped - fps_dedup)}M)")


if __name__ == "__main__":
    main()
