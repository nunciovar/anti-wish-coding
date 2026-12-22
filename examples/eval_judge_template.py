"""
只读物理裁判脚本示例（Read-Only Judge Template）
规则：
1. AI Agent 禁止修改本文件；仅允许修改被测求解器/拟合模块以通过校验。
2. 禁止在裁判脚本中硬编码具体实验结果常量，所有被测数据与元数据必须动态读取。
3. 校验失败时直接抛出明确物理/统计错误，禁止仅匹配日志字符串前缀。
"""

import numpy as np


def check_probability_axioms(survival_fn, sigma_grid=None):
    """校验存活概率 P_s(sigma) 的基本数学边界与单调性。"""
    if sigma_grid is None:
        sigma_grid = np.linspace(0.0, 500.0, 1000)
    ps = np.asarray(survival_fn(sigma_grid), dtype=float)
    assert np.all(np.isfinite(ps)), "存活概率出现 NaN 或 Inf"
    assert abs(ps[0] - 1.0) < 1e-9, f"P_s(0) 应为 1，实际为 {ps[0]}"
    assert ps[-1] < 1e-3, f"高应力下 P_s 未趋近 0，实际为 {ps[-1]}"
    assert np.all(np.diff(ps) <= 1e-12), "存活概率不满足单调非增"


def check_synthetic_recovery(fit_fn, m_true=6.0, sigma0_true=120.0, n_samples=5000, seed=42):
    """合成数据参数还原测试：检查拟合器能否从独立合成数据中还原真值。"""
    rng = np.random.default_rng(seed)
    u = rng.uniform(1e-6, 1.0 - 1e-6, size=n_samples)
    synthetic_strength = sigma0_true * (-np.log(u)) ** (1.0 / m_true)

    m_hat, sigma0_hat = fit_fn(synthetic_strength)
    rel_err_m = abs(m_hat - m_true) / m_true
    rel_err_s0 = abs(sigma0_hat - sigma0_true) / sigma0_true
    assert rel_err_m < 0.05, f"形状参数 m 还原偏差过大: {m_hat:.3f} vs {m_true:.3f}"
    assert rel_err_s0 < 0.03, f"尺度参数 sigma0 还原偏差过大: {sigma0_hat:.3f} vs {sigma0_true:.3f}"
    return {"m_hat": float(m_hat), "sigma0_hat": float(sigma0_hat)}


def check_scale_invariance(fit_fn, data, scale=1000.0):
    """单位缩放不变性：应力放大 scale 倍时，m 不变、sigma0 同步放大 scale 倍。"""
    m1, s1 = fit_fn(data)
    m2, s2 = fit_fn(np.asarray(data) * scale)
    assert abs(m1 - m2) / max(abs(m1), 1e-12) < 1e-4, f"缩放后 m 变化: {m1} -> {m2}"
    assert abs(s2 / s1 - scale) / scale < 1e-4, f"缩放后 sigma0 比例异常: {s2 / s1}"


def check_run_diagnostics(
    meta: dict,
    max_unconverged: int = 0,
    max_neg_clips: int = 0,
    require_independent: bool = True,
):
    """动态读取运行元数据中的诊断计数，防止“只打印不检查”。"""
    for key in ("unconverged_steps", "neg_energy_clips", "is_independent_sample"):
        assert key in meta, f"运行元数据缺少必备诊断字段: {key}"
    assert meta["unconverged_steps"] <= max_unconverged, (
        f"存在未收敛步数: {meta['unconverged_steps']} > {max_unconverged}"
    )
    assert meta["neg_energy_clips"] <= max_neg_clips, (
        f"存在异常负能量截断: {meta['neg_energy_clips']} > {max_neg_clips}"
    )
    if require_independent:
        assert meta["is_independent_sample"] is True, (
            f"当前样本不是独立验证样本: is_independent_sample={meta['is_independent_sample']!r}"
        )


if __name__ == "__main__":
    def demo_survival(sigma, m=6.0, sigma0=120.0):
        return np.exp(-((sigma / sigma0) ** m))

    def demo_lsq_fit(samples):
        x = np.sort(np.asarray(samples, dtype=float))
        n = len(x)
        p_fail = (np.arange(1, n + 1) - 0.5) / n
        lx = np.log(x)
        ly = np.log(-np.log(1.0 - p_fail))
        m_hat, intercept = np.polyfit(lx, ly, 1)
        sigma0_hat = np.exp(-intercept / m_hat)
        return m_hat, sigma0_hat

    check_probability_axioms(demo_survival)
    res = check_synthetic_recovery(demo_lsq_fit)
    rng = np.random.default_rng(0)
    sample = 120.0 * (-np.log(rng.uniform(1e-4, 1 - 1e-4, 500))) ** (1.0 / 6.0)
    check_scale_invariance(demo_lsq_fit, sample)
    check_run_diagnostics({"unconverged_steps": 0, "neg_energy_clips": 0, "is_independent_sample": True})
    print("PASS: 所有物理/统计不变量与诊断检查通过 ->", res)
