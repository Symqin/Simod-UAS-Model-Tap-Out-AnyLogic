#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_anylogic_model.py
=======================
Generator file proyek AnyLogic 8.9.10 Personal Learning Edition (TapOutModel.alp)
untuk Simod-UAS-Model-Tap-Out berdasarkan hasil kalibrasi & input modeling dari
tap_out_simpy.py:
  - ./data/00_parameter_model.csv
  - ./data/input_models.json

Output:
  - ./TapOutModel/TapOutModel.alp
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PARAMS_CSV = BASE_DIR / "data" / "00_parameter_model.csv"
MODELS_JSON = BASE_DIR / "data" / "input_models.json"
OUT_ALP = BASE_DIR / "TapOutModel" / "TapOutModel.alp"

# Exact 71 ConvertersApplied UUIDs from user's AnyLogic 8.9.10.202609241721 Model.alp
CONVERTERS_UUIDS = [
    "9f7858c9-b2c8-4ead-9244-fd08833f642b",
    "404652e6-561a-404c-aab2-ab7415f40ef5",
    "6fd6cd57-6dfe-4fc6-be0b-c74065351957",
    "3325dc48-3ad4-41e3-836f-dfd0e98fe1ed",
    "bb27038a-0f3a-48bb-b235-4a44066a14aa",
    "3f69ef3d-706e-41a6-8af0-11658c5eef68",
    "3f6fe405-e047-4304-91d6-6eee206d1106",
    "820d2b51-5b4a-48e7-b0b6-e46418e3c0f2",
    "630818fa-8975-4b70-976f-03180dce01db",
    "7c7e471c-004e-495e-a4ad-d840620ab38e",
    "3e38ff63-1f70-4ec0-b42c-e879b146785d",
    "b1eb86e4-14b3-405c-8257-56b80f1b485d",
    "d55f9fb6-86bb-45ea-9db1-79cecfa0ce91",
    "ab77aafd-8f02-4354-b789-928d45b1f73c",
    "e4f14fd7-1c4a-42e9-b91d-db2415f475db",
    "6d208120-6c7a-45a6-b411-402f18890d9b",
    "1816cdd0-177c-4973-9e88-dd8b95318556",
    "5c23f62f-06dc-46ad-8ead-688ec434e3e5",
    "5c7d7990-3f35-41eb-ae16-d0c16098acc6",
    "02a16c52-a834-4f30-b6af-a6aee51a294e",
    "f0988929-2718-4984-a1b6-c1f2ce152f1f",
    "1c9d9cfe-ea2b-43f9-8f62-dc31d8ed3ae1",
    "34cb742a-8ba4-47a7-87e6-f2685fe69e97",
    "4fe10751-c399-4752-94b7-30113ad45070",
    "c13fe5ac-6466-446e-886a-12df1431b1eb",
    "714f9ca2-426e-4bff-8569-2d18f58fdcf8",
    "045aeb5f-1087-4ac7-9702-a49404e7f7e8",
    "840e9a0a-de98-4b7d-a172-f9bbda2d6b98",
    "e342358b-75ed-4812-9376-6043fb6cb473",
    "f3d5ccdc-1bb3-466f-871d-f6b92a26cbb4",
    "59acb6fb-561c-4038-b722-a596a748b3c7",
    "be7e6726-05c0-4228-821d-a8df91aeb5bc",
    "df4a6a60-9ce8-4c6c-91c0-ad5a5d732259",
    "47491eb9-4606-42bd-8399-125a2b95fded",
    "9b2d1306-5d19-439a-8f2c-b144dd7e22fa",
    "ef421152-8732-4f97-9acb-c8e9a6890d5e",
    "d48f8080-25b1-44f5-8322-7bf2712ff974",
    "6c4de826-daad-4cd4-b703-51dfe803e822",
    "01af22d6-6889-4e98-a3df-e6eddc40fc92",
    "ea3b3dbe-cca2-4bde-957b-feaef7e18789",
    "e737c8c6-b526-4f88-b89e-554e205b0614",
    "efd24e87-d7f7-425f-9cb0-3ee17c7b2116",
    "a62607e6-047e-4910-a1ec-5426bf9283b5",
    "64dceb5b-de05-47c7-8e40-e9b293e80d75",
    "8d51c652-6aee-4de8-ba03-47b289a13ec5",
    "51d7b5ce-5664-4750-b1a0-fabcdc31e49a",
    "6522e3af-aa9e-421c-b667-e11db73cd8ca",
    "9ac073a0-7abf-4dff-826f-9c44d4780590",
    "2da9c21c-adc7-405a-a36e-46fbd9dfcd42",
    "fe4d1053-9c84-4221-bac7-cb489a7064ff",
    "1f005f88-e6d7-4bdc-81fa-3acf4c89cf64",
    "42dc5a7c-d7b1-4653-92b9-9359b46cc2d4",
    "e25721a9-34f9-479c-a4c3-31f5ec9e117d",
    "506d1de3-06df-4131-9e88-e43f1768e3d8",
    "e6625695-25a2-43d0-9056-1e9a1a594b1e",
    "91990287-4edf-4e38-aa6c-66d0e906807b",
    "2216cdd0-177c-5678-9e88-dd8b95312234",
    "1737c8c6-b526-4dd8-589e-ee4e205b06f4",
    "6a43bef6-8b70-4253-a828-82c3ab399655",
    "0a27038a-0f3a-48bb-b235-4a44066a1402",
    "0a9ec2c3-5e18-4c0a-a183-fd86d9d9a08b",
    "2216cdd0-177c-5678-9e88-dd8b95313334",
    "92afa9c7-cb47-45df-8559-1b947cbeacee",
    "896f4ff2-c039-43e1-8c65-183592ba63e2",
    "eada5e9c-56b7-4492-b3b1-03f1eb36a209",
    "2216cdd0-177c-5678-9e88-dd8b95313335",
    "5b8ebeed-6b58-4c3a-8d5f-0958b1a90ce6",
    "c39ae7a6-edcf-4673-923a-96829a5df80c",
    "af233c46-2e37-4dd0-a79f-cc6184140b1c",
    "53a0a65d-9a11-4cd9-8e3a-c6852af4d6e3",
    "01593659-ae66-4c89-b2b6-9a95d1c1f509",
]


class IdGen:
    def __init__(self, start: int = 1797000000001):
        self._cur = start

    def next(self) -> int:
        val = self._cur
        self._cur += 1
        return val


def cdata(text: str) -> str:
    safe = str(text).replace("]]>", "]]]]><![CDATA[>")
    return f"<![CDATA[{safe}]]>"


def format_double_array(vals: list[float], indent: str = "        ", per_line: int = 10) -> str:
    lines = []
    for i in range(0, len(vals), per_line):
        chunk = ", ".join(repr(float(v)) for v in vals[i : i + per_line])
        lines.append(f"{indent}{chunk}")
    return ",\n".join(lines)


def load_data() -> tuple[list[dict], dict]:
    with open(PARAMS_CSV, "r", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    with open(MODELS_JSON, "r", encoding="utf-8") as fh:
        models = json.load(fh)
    return rows, models


def build_main_additional_code(cells: list[dict], models: dict) -> str:
    cell_names = ", ".join(json.dumps(r["key"]) for r in cells)
    lanes_k = ", ".join(str(int(r["lanes_k"])) for r in cells)
    lanes_r = ", ".join(str(int(r["lanes_r"])) for r in cells)
    rates_h = ", ".join(repr(float(r["rate_per_hour"])) for r in cells)
    p_rfids = ", ".join(repr(float(r["p_rfid"])) for r in cells)

    emp_decls = []
    emp_k_entries = []
    emp_r_entries = []
    svc_switch_k = []
    svc_switch_r = []

    for ci, r in enumerate(cells):
        key = r["key"]
        for is_rfid, lane_lbl in ((False, "Karcis"), (True, "RFID")):
            m = models[f"{key}|{lane_lbl}"]
            kind = m["kind"]
            name = m["name"]
            if kind == "parametric" and name == "gamma":
                alpha, _loc, scale = m["params"]
                expr = f"gamma({alpha!r}, {scale!r}, 0.0)"
                emp_ref = "new double[0]"
            elif kind == "parametric" and name == "invgauss":
                mu_scipy, _loc, scale = m["params"]
                # scipy invgauss(mu, loc=0, scale) => IG mean = mu * scale, IG shape = scale
                mu_ig = mu_scipy * scale
                lam_ig = scale
                expr = f"sampleInvGauss({mu_ig!r}, {lam_ig!r})"
                emp_ref = "new double[0]"
            elif kind == "empirical":
                arr_name = f"EMP_{key.replace('-', '_')}_{lane_lbl.upper()}"
                vals = sorted(float(v) for v in m["x"])
                emp_decls.append(
                    f"private static final double[] {arr_name} = new double[] {{\n"
                    f"{format_double_array(vals)}\n"
                    f"    }};"
                )
                expr = f"sampleEmpirical({arr_name})"
                emp_ref = arr_name
            else:
                raise ValueError(f"Unsupported distribution for {key}|{lane_lbl}: {kind}/{name}")

            case_line = f"            case {ci}: val = {expr}; break;"
            if is_rfid:
                svc_switch_r.append(case_line)
                emp_r_entries.append(emp_ref)
            else:
                svc_switch_k.append(case_line)
                emp_k_entries.append(emp_ref)

    emp_block = "\n".join(emp_decls)
    switch_k_block = "\n".join(svc_switch_k)
    switch_r_block = "\n".join(svc_switch_r)
    k_model_names = ", ".join(json.dumps(models[f"{r['key']}|Karcis"]["name"]) for r in cells)
    r_model_names = ", ".join(json.dumps(models[f"{r['key']}|RFID"]["name"]) for r in cells)

    return f"""// =========================================================================
// Data Parameter Sel & Model Waktu Layanan (diturunkan dari input_models.json)
// =========================================================================
public static final String[] CELL_NAMES = new String[] {{ {cell_names} }};
public static final int[] CELL_LANES_K = new int[] {{ {lanes_k} }};
public static final int[] CELL_LANES_R = new int[] {{ {lanes_r} }};
public static final double[] CELL_RATE_PER_HOUR = new double[] {{ {rates_h} }};
public static final double[] CELL_P_RFID = new double[] {{ {p_rfids} }};
public static final String[] SCENARIO_NAMES = new String[] {{ "As-Is", "Full RFID", "Full Karcis" }};
public static final String[] MODEL_NAME_K = new String[] {{ {k_model_names} }};
public static final String[] MODEL_NAME_R = new String[] {{ {r_model_names} }};

// Sampel empiris terurut (identik dengan input_models.json)
{emp_block}

// Jejak per-kendaraan untuk perhitungan metrik eksak (sama dengan tap_out_simpy.py)
private final ArrayList<Double> logArr = new ArrayList<>();
private final ArrayList<Double> logStart = new ArrayList<>();
private final ArrayList<Double> logEnd = new ArrayList<>();
private final ArrayList<Double> logSvc = new ArrayList<>();
private final ArrayList<Boolean> logRfid = new ArrayList<>();
private int inSystemCount = 0;

// Sampler Inverse Gaussian (Michael-Schucany-Haas, 1976)
// Menggunakan getDefaultRandomGenerator().nextGaussian() agar urutan argumen aman
// dan reproduktif mengikuti seed eksperimen AnyLogic.
public double sampleInvGauss(double mu, double lambda) {{
    Random rng = getDefaultRandomGenerator();
    double v = rng.nextGaussian();
    double y = v * v;
    double x = mu + (mu * mu * y) / (2.0 * lambda)
        - (mu / (2.0 * lambda)) * Math.sqrt(4.0 * mu * lambda * y + mu * mu * y * y);
    double u = rng.nextDouble();
    double candidate = (u <= mu / (mu + x)) ? x : (mu * mu / x);
    return Math.max(1e-6, candidate);
}}

// Sampler Distribusi Empiris (inverse-CDF persis tap_out_simpy.py)
public double sampleEmpirical(double[] sortedSamples) {{
    double u = getDefaultRandomGenerator().nextDouble();
    u = Math.max(1e-12, Math.min(1.0 - 1e-12, u));
    int idx = (int) Math.min(Math.floor(u * sortedSamples.length), sortedSamples.length - 1);
    return sortedSamples[idx];
}}

public double sampleServiceTime(int cIdx, boolean isRfid) {{
    double val = 1.0;
    if (isRfid) {{
        switch (cIdx) {{
{switch_r_block}
            default: val = 1.0; break;
        }}
    }} else {{
        switch (cIdx) {{
{switch_k_block}
            default: val = 1.0; break;
        }}
    }}
    return Math.max(1e-6, val);
}}

// =========================================================================
// Helper Konfigurasi Sel, Skenario, & Jalur
// =========================================================================
public int safeCellIndex() {{
    return Math.max(0, Math.min(CELL_NAMES.length - 1, cellIndex));
}}

public int safeScenarioIndex() {{
    return Math.max(0, Math.min(SCENARIO_NAMES.length - 1, scenarioIndex));
}}

public String getCellName() {{
    return CELL_NAMES[safeCellIndex()];
}}

public String getScenarioName() {{
    return SCENARIO_NAMES[safeScenarioIndex()];
}}

public int getActiveLanesK() {{
    int c = safeCellIndex();
    int tot = CELL_LANES_K[c] + CELL_LANES_R[c];
    int s = safeScenarioIndex();
    if (s == 1) return 0;       // Full RFID
    if (s == 2) return tot;     // Full Karcis
    return CELL_LANES_K[c];     // As-Is
}}

public int getActiveLanesR() {{
    int c = safeCellIndex();
    int tot = CELL_LANES_K[c] + CELL_LANES_R[c];
    int s = safeScenarioIndex();
    if (s == 1) return tot;     // Full RFID
    if (s == 2) return 0;       // Full Karcis
    return CELL_LANES_R[c];     // As-Is
}}

public int getTotalActiveLanes() {{
    return getActiveLanesK() + getActiveLanesR();
}}

public double getPRfid() {{
    int s = safeScenarioIndex();
    if (s == 1) return 1.0;
    if (s == 2) return 0.0;
    return CELL_P_RFID[safeCellIndex()];
}}

public double getArrivalRatePerSecond() {{
    if (arrivalsClosed) return 0.0;
    return CELL_RATE_PER_HOUR[safeCellIndex()] * rateMultiplier / 3600.0;
}}

public boolean isLaneActive(int idx) {{
    return idx >= 0 && idx < getTotalActiveLanes();
}}

// Penataan jalur: indeks 0..lanesK-1 adalah Karcis, sisanya sampai lanesK+lanesR-1 adalah RFID
public boolean isLaneRfid(int idx) {{
    return idx >= getActiveLanesK() && idx < getTotalActiveLanes();
}}

public String getLaneRoleLabel(int idx) {{
    if (!isLaneActive(idx)) return "Nonaktif";
    return isLaneRfid(idx) ? "RFID" : "Karcis";
}}

public int getLaneQueueSize(int idx) {{
    if (idx == 0) return queueLane1.size();
    if (idx == 1) return queueLane2.size();
    if (idx == 2) return queueLane3.size();
    return 0;
}}

public int getLaneBusy(int idx) {{
    if (idx == 0) return delayLane1.size();
    if (idx == 1) return delayLane2.size();
    if (idx == 2) return delayLane3.size();
    return 0;
}}

public int getLaneLoad(int idx) {{
    return getLaneQueueSize(idx) + getLaneBusy(idx);
}}

public int getTotalQueueSize() {{
    return queueLane1.size() + queueLane2.size() + queueLane3.size();
}}

public int getTotalBusy() {{
    return delayLane1.size() + delayLane2.size() + delayLane3.size();
}}

public int getTotalInSystem() {{
    return inSystemCount;
}}

// Join-the-Shortest-Queue (JSQ): pilih jalur aktif bertipe sama dengan (antrian + sibuk)
// paling kecil; seri diputus ke indeks jalur terendah (identik tap_out_simpy.py).
public int chooseShortestLane(boolean isRfid) {{
    int bestIdx = -1;
    int bestLoad = Integer.MAX_VALUE;
    int total = getTotalActiveLanes();
    for (int j = 0; j < total; j++) {{
        if (isLaneRfid(j) != isRfid) continue;
        int ld = getLaneLoad(j);
        if (ld < bestLoad) {{
            bestLoad = ld;
            bestIdx = j;
        }}
    }}
    return bestIdx >= 0 ? bestIdx : 0;
}}

// =========================================================================
// Hook Siklus Hidup Kendaraan & Pengosongan Sistem (Drain)
// =========================================================================
public void onVehicleArrive(Vehicle v) {{
    v.arrivalTime = time();
    v.isRfid = (getDefaultRandomGenerator().nextDouble() < getPRfid());
    v.serviceTime = sampleServiceTime(safeCellIndex(), v.isRfid);
    v.laneIdx = chooseShortestLane(v.isRfid);
    nArrivalsAll++;
    inSystemCount++;
}}

public void onVehicleExit(Vehicle v) {{
    double endT = time();
    logArr.add(v.arrivalTime);
    logStart.add(v.serviceStartTime);
    logEnd.add(endT);
    logSvc.add(v.serviceTime);
    logRfid.add(v.isRfid);
    if (endT <= sessionDuration + 1e-9) {{
        nServedInWindow++;
    }}
    inSystemCount = Math.max(0, inSystemCount - 1);
    checkDrainComplete();
}}

public void checkDrainComplete() {{
    if (arrivalsClosed && inSystemCount == 0 && !metricsFinalized) {{
        finalizeMetrics();
        finishSimulation();
    }}
}}

// =========================================================================
// Perhitungan Metrik Eksak (identik dengan compute_metrics di tap_out_simpy.py)
// =========================================================================
private double overlap(double a, double b, double lo, double hi) {{
    return Math.max(0.0, Math.min(b, hi) - Math.max(a, lo));
}}

private double percentileLinear(ArrayList<Double> vals, double p) {{
    if (vals.isEmpty()) return Double.NaN;
    double[] arr = new double[vals.size()];
    for (int i = 0; i < vals.size(); i++) arr[i] = vals.get(i);
    Arrays.sort(arr);
    if (arr.length == 1) return arr[0];
    double pos = (p / 100.0) * (arr.length - 1);
    int lo = (int) Math.floor(pos);
    int hi = (int) Math.ceil(pos);
    double frac = pos - lo;
    return arr[lo] + frac * (arr[hi] - arr[lo]);
}}

private int maxQueueForMask(int mode) {{
    // mode: 0=Semua, 1=Karcis, 2=RFID
    ArrayList<double[]> events = new ArrayList<>();
    for (int i = 0; i < logArr.size(); i++) {{
        boolean r = logRfid.get(i);
        if (mode == 1 && r) continue;
        if (mode == 2 && !r) continue;
        double a = logArr.get(i);
        double s = logStart.get(i);
        if (s > a + 1e-12) {{
            events.add(new double[] {{ a, 1.0 }});
            events.add(new double[] {{ s, -1.0 }});
        }}
    }}
    if (events.isEmpty()) return 0;
    events.sort((e1, e2) -> {{
        int cmp = Double.compare(e1[0], e2[0]);
        if (cmp != 0) return cmp;
        return Double.compare(e1[1], e2[1]); // keluar antrian (-1) diproses dulu
    }});
    int cur = 0;
    int maxQ = 0;
    for (double[] ev : events) {{
        cur += (int) ev[1];
        if (cur > maxQ) maxQ = cur;
    }}
    return maxQ;
}}

private double[] computeGroupMetrics(int mode, int capacity) {{
    // Return: [wqMean, wqP95, wqMax, pWait0, pWaitThr, wMean, wP95, lqAvg, lqMax, util, load, overtime]
    double T = sessionDuration;
    ArrayList<Double> wqs = new ArrayList<>();
    ArrayList<Double> ws = new ArrayList<>();
    double sumWq = 0.0, maxWq = 0.0, sumW = 0.0, sumSvc = 0.0;
    int cntWait0 = 0, cntWaitThr = 0;
    double qArea = 0.0, busyArea = 0.0, maxEnd = 0.0;

    for (int i = 0; i < logArr.size(); i++) {{
        boolean r = logRfid.get(i);
        if (mode == 1 && r) continue;
        if (mode == 2 && !r) continue;
        double a = logArr.get(i);
        double s = logStart.get(i);
        double e = logEnd.get(i);
        double svc = logSvc.get(i);
        double wq = Math.max(0.0, s - a);
        double w = Math.max(0.0, e - a);
        wqs.add(wq);
        ws.add(w);
        sumWq += wq;
        if (wq > maxWq) maxWq = wq;
        if (wq > 1e-9) cntWait0++;
        if (wq > waitThreshold) cntWaitThr++;
        sumW += w;
        sumSvc += svc;
        qArea += overlap(a, s, 0.0, T);
        busyArea += overlap(s, e, 0.0, T);
        if (e > maxEnd) maxEnd = e;
    }}

    int n = wqs.size();
    double[] res = new double[12];
    Arrays.fill(res, Double.NaN);
    if (n > 0) {{
        res[0] = sumWq / n;
        res[1] = percentileLinear(wqs, 95.0);
        res[2] = maxWq;
        res[3] = (double) cntWait0 / n;
        res[4] = (double) cntWaitThr / n;
        res[5] = sumW / n;
        res[6] = percentileLinear(ws, 95.0);
        res[7] = qArea / T;
        res[8] = (double) maxQueueForMask(mode);
        if (capacity > 0) {{
            res[9] = busyArea / (capacity * T);
            res[10] = sumSvc / (capacity * T);
        }}
        res[11] = Math.max(0.0, maxEnd - T);
    }} else if (capacity > 0) {{
        res[7] = 0.0;
        res[8] = 0.0;
        res[9] = 0.0;
        res[10] = 0.0;
        res[11] = 0.0;
    }}
    return res;
}}

public void finalizeMetrics() {{
    if (metricsFinalized) return;
    metricsFinalized = true;
    int cAll = getTotalActiveLanes();
    int cK = getActiveLanesK();
    int cR = getActiveLanesR();

    double[] mAll = computeGroupMetrics(0, cAll);
    wqMean = mAll[0];
    wqP95 = mAll[1];
    wqMax = mAll[2];
    pWaitGt0 = mAll[3];
    pWaitGtThr = mAll[4];
    wMean = mAll[5];
    wP95 = mAll[6];
    lqAvg = mAll[7];
    lqMax = mAll[8];
    utilMean = mAll[9];
    loadMean = mAll[10];
    overtimeS = mAll[11];

    double[] mK = computeGroupMetrics(1, cK);
    wqMeanKarcis = mK[0];
    lqAvgKarcis = mK[7];
    utilKarcis = mK[9];

    double[] mR = computeGroupMetrics(2, cR);
    wqMeanRfid = mR[0];
    lqAvgRfid = mR[7];
    utilRfid = mR[9];
}}

// Getter langsung untuk tampilan live dashboard sebelum selesai
public String getPhaseLabel() {{
    if (metricsFinalized) return "Selesai (System Drained)";
    if (arrivalsClosed) return "Pengosongan Antrian (Drain)";
    return "Kedatangan Aktif";
}}

public double getLiveWqMean() {{
    if (metricsFinalized) return wqMean;
    if (logArr.isEmpty()) return 0.0;
    double sum = 0.0;
    for (int i = 0; i < logArr.size(); i++) sum += Math.max(0.0, logStart.get(i) - logArr.get(i));
    return sum / logArr.size();
}}

public double getLiveWqMax() {{
    if (metricsFinalized) return wqMax;
    double mx = 0.0;
    for (int i = 0; i < logArr.size(); i++) {{
        double wq = Math.max(0.0, logStart.get(i) - logArr.get(i));
        if (wq > mx) mx = wq;
    }}
    return mx;
}}

public double getLiveUtil() {{
    if (metricsFinalized) return utilMean;
    double t = Math.min(time(), sessionDuration);
    int c = getTotalActiveLanes();
    if (t <= 1e-6 || c <= 0) return 0.0;
    double busy = 0.0;
    for (int i = 0; i < logArr.size(); i++) busy += overlap(logStart.get(i), logEnd.get(i), 0.0, t);
    return Math.min(1.0, busy / (c * t));
}}

public String getLiveSummaryText() {{
    return String.format(
        "Status        : %s\\n" +
        "Kedatangan    : %d kendaraan\\n" +
        "Selesai (<=T) : %d kendaraan\\n" +
        "Di sistem     : %d (antre=%d, sibuk=%d)\\n" +
        "Wq rata-rata  : %.2f s\\n" +
        "Wq maks       : %.2f s\\n" +
        "Wq P95        : %s\\n" +
        "Lq rata-rata  : %s\\n" +
        "Utilisasi     : %.1f%%\\n" +
        "Overtime      : %.1f s",
        getPhaseLabel(),
        nArrivalsAll,
        nServedInWindow,
        getTotalInSystem(), getTotalQueueSize(), getTotalBusy(),
        getLiveWqMean(),
        getLiveWqMax(),
        metricsFinalized ? String.format("%.2f s", wqP95) : "(akhir run)",
        metricsFinalized ? String.format("%.3f kend", lqAvg) : String.format("%d (live)", getTotalQueueSize()),
        100.0 * getLiveUtil(),
        metricsFinalized ? overtimeS : Math.max(0.0, time() - sessionDuration)
    );
}}

public String getHeaderSubtitle() {{
    return String.format(
        "Sel: %s | Skenario: %s (Karcis=%d, RFID=%d) | Pengali Laju: %.2fx | t = %.0f / %.0f s | %s",
        getCellName(), getScenarioName(), getActiveLanesK(), getActiveLanesR(),
        rateMultiplier, time(), sessionDuration, getPhaseLabel()
    );
}}

public String getLaneCardText(int idx) {{
    if (!isLaneActive(idx)) {{
        return String.format("JALUR %d\\n[ NONAKTIF ]", idx + 1);
    }}
    String tipe = getLaneRoleLabel(idx);
    int q = getLaneQueueSize(idx);
    int b = getLaneBusy(idx);
    String modelNm = isLaneRfid(idx) ? MODEL_NAME_R[safeCellIndex()] : MODEL_NAME_K[safeCellIndex()];
    return String.format(
        "JALUR %d (%s)\\nModel: %s\\nAntre: %d  |  Status: %s",
        idx + 1, tipe, modelNm, q, b > 0 ? "SIBUK" : "KOSONG"
    );
}}

public java.awt.Color getLaneFillColor(int idx) {{
    if (!isLaneActive(idx)) return new java.awt.Color(0xD8, 0xD8, 0xD8);          // nonaktif (abu)
    if (getLaneBusy(idx) > 0) return isLaneRfid(idx)
        ? new java.awt.Color(0x22, 0x8B, 0xE6) : new java.awt.Color(0xFF, 0x98, 0x00); // sibuk (biru / oranye)
    return isLaneRfid(idx)
        ? new java.awt.Color(0xCD, 0xE8, 0xFF) : new java.awt.Color(0xFF, 0xF3, 0xB0); // kosong (biru muda / kuning muda)
}}

// Helper visualisasi 2D Gerbang Keluar (booth, lampu LED, palang pintu animasi, & label)
public java.awt.Color getGateBoothColor(int idx) {{
    if (!isLaneActive(idx)) return new java.awt.Color(0x64, 0x74, 0x8B);          // abu nonaktif
    return isLaneRfid(idx)
        ? new java.awt.Color(0x1D, 0x4E, 0xD8)                                    // biru RFID
        : new java.awt.Color(0xEA, 0x58, 0x0C);                                   // oranye Karcis
}}

public java.awt.Color getGateLampColor(int idx) {{
    if (!isLaneActive(idx)) return new java.awt.Color(0x94, 0xA3, 0xB8);          // abu mati
    return getLaneBusy(idx) > 0
        ? new java.awt.Color(0xEF, 0x44, 0x44)                                    // merah sibuk
        : new java.awt.Color(0x22, 0xC5, 0x5E);                                   // hijau kosong
}}

public java.awt.Color getBarrierColor(int idx) {{
    if (!isLaneActive(idx)) return new java.awt.Color(0x64, 0x74, 0x8B);          // abu nonaktif
    return getLaneBusy(idx) > 0
        ? new java.awt.Color(0xDC, 0x26, 0x26)                                    // merah tertutup
        : new java.awt.Color(0x16, 0xA3, 0x4A);                                   // hijau terbuka
}}

public double getBarrierRotation(int idx) {{
    if (!isLaneActive(idx) || getLaneBusy(idx) > 0) return 0.0;                   // vertikal (menutup jalur)
    return -1.35;                                                                 // terangkat (membuka jalur)
}}

public String getLaneShortLabel(int idx) {{
    if (!isLaneActive(idx)) {{
        return String.format("J%d · Nonaktif", idx + 1);
    }}
    return String.format("J%d · %s\\nAntre: %d", idx + 1, getLaneRoleLabel(idx), getLaneQueueSize(idx));
}}"""


def xml_plain_var(gen: IdGen, name: str, jtype: str, init_code: str | None, x: int, y: int, access: str = "public") -> str:
    init_xml = ""
    if init_code is not None:
        init_xml = f"""
						<InitialValue Class="CodeValue">
							<Code>{cdata(init_code)}</Code>
						</InitialValue>"""
    return f"""				<Variable Class="PlainVariable">
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>10</X><Y>0</Y></Label>
					<PublicFlag>false</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>true</ShowLabel>
					<Properties SaveInSnapshot="true" Constant="false" AccessType="{access}" StaticVariable="false">
						<Type>{cdata(jtype)}</Type>{init_xml}
					</Properties>
				</Variable>"""


def xml_param_var(gen: IdGen, pid: int, name: str, jtype: str, default_code: str, x: int, y: int) -> str:
    return f"""				<Variable Class="Parameter">
					<Id>{pid}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>15</X><Y>0</Y></Label>
					<PublicFlag>false</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>true</ShowLabel>
					<Properties SaveInSnapshot="true" ModificatorType="STATIC">
						<Type>{cdata(jtype)}</Type>
						<UnitType>NONE</UnitType>
						<SdArray>false</SdArray>
						<DefaultValue Class="CodeValue">
							<Code>{cdata(default_code)}</Code>
						</DefaultValue>
						<ParameterEditor>
							<Id>{gen.next()}</Id>
							<EditorContolType>TEXT_BOX</EditorContolType>
							<MinSliderValue>0</MinSliderValue>
							<MaxSliderValue>100</MaxSliderValue>
							<DelimeterType>NO_DELIMETER</DelimeterType>
						</ParameterEditor>
					</Properties>
				</Variable>"""


def xml_embedded_pml(gen: IdGen, name: str, cls_name: str, generic_item: str, x: int, y: int, label_y: int, params: list[tuple[str, str, str | None]]) -> str:
    """params: list of (param_name, code_value, unit_or_None). unit_or_None uses CodeValue vs CodeUnitValue."""
    p_xml = []
    for pn, pcode, punit in params:
        if pcode == "":
            p_xml.append(f"""						<Parameter>
							<Name>{cdata(pn)}</Name>
						</Parameter>""")
        elif punit is None:
            p_xml.append(f"""						<Parameter>
							<Name>{cdata(pn)}</Name>
							<Value Class="CodeValue">
								<Code>{cdata(pcode)}</Code>
							</Value>
						</Parameter>""")
        else:
            unit_cls = "RateUnits" if punit.startswith("PER_") else "TimeUnits"
            p_xml.append(f"""						<Parameter>
							<Name>{cdata(pn)}</Name>
							<Value Class="CodeUnitValue">
								<Code>{cdata(pcode)}</Code>
								<Unit Class="{unit_cls}">{cdata(punit)}</Unit>
							</Value>
						</Parameter>""")
    return f"""				<EmbeddedObject>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>0</X><Y>{label_y}</Y></Label>
					<PublicFlag>false</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>true</ShowLabel>
					<ActiveObjectClass>
						<PackageName>{cdata("com.anylogic.libraries.processmodeling")}</PackageName>
						<ClassName>{cdata(cls_name)}</ClassName>
					</ActiveObjectClass>
					<GenericParameterSubstitute>
						<GenericParameterSubstituteReference>
							<PackageName>{cdata("com.anylogic.libraries.processmodeling")}</PackageName>
							<ClassName>{cdata(cls_name)}</ClassName>
							<ItemName>{cdata(generic_item)}</ItemName>
						</GenericParameterSubstituteReference>
						<GenericParameterSubstituteValue Class="CodeValue">
							<Code>{cdata("Vehicle")}</Code>
						</GenericParameterSubstituteValue>
					</GenericParameterSubstitute>
					<Parameters>
{chr(10).join(p_xml)}
					</Parameters>
					<ReplicationFlag>false</ReplicationFlag>
					<Replication Class="CodeValue">
						<Code>{cdata("100")}</Code>
					</Replication>
					<CollectionType>ARRAY_LIST_BASED</CollectionType>
					<InitialSpeedCode Class="CodeUnitValue">
						<Code>{cdata("10")}</Code>
						<Unit Class="SpeedUnits">{cdata("MPS")}</Unit>
					</InitialSpeedCode>
					<InitialLocationType>AT_ANIMATION_POSITION</InitialLocationType>
					<XCode Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</XCode>
					<YCode Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</YCode>
					<ZCode Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</ZCode>
					<ColumnCode Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</ColumnCode>
					<RowCode Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</RowCode>
					<LatitudeCode Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</LatitudeCode>
					<LongitudeCode Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</LongitudeCode>
					<LocationNameCode Class="CodeValue">
						<Code>{cdata('""')}</Code>
					</LocationNameCode>
					<InitializationType>SPECIFIED_NUMBER</InitializationType>
					<InitializationDatabaseTableQuery>
						<TableReference>
						</TableReference>
					</InitializationDatabaseTableQuery>
					<InitializationDatabaseType>ONE_AGENT_PER_DATABASE_RECORD</InitializationDatabaseType>
					<QuantityColumn>
					</QuantityColumn>
				</EmbeddedObject>"""


def xml_connector(
    gen: IdGen,
    name: str,
    src_obj: str,
    src_cls: str,
    src_port: str,
    tgt_obj: str,
    tgt_cls: str,
    tgt_port: str,
    x: int,
    y: int,
    dx: int,
    dy: int,
) -> str:
    return f"""				<Connector>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>10</X><Y>0</Y></Label>
					<PublicFlag>false</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<SourceEmbeddedObjectReference>
						<PackageName>{cdata("tapoutmodel")}</PackageName>
						<ClassName>{cdata("Main")}</ClassName>
						<ItemName>{cdata(src_obj)}</ItemName>
					</SourceEmbeddedObjectReference>
					<SourceConnectableItemReference>
						<PackageName>{cdata("com.anylogic.libraries.processmodeling")}</PackageName>
						<ClassName>{cdata(src_cls)}</ClassName>
						<ItemName>{cdata(src_port)}</ItemName>
					</SourceConnectableItemReference>
					<TargetEmbeddedObjectReference>
						<PackageName>{cdata("tapoutmodel")}</PackageName>
						<ClassName>{cdata("Main")}</ClassName>
						<ItemName>{cdata(tgt_obj)}</ItemName>
					</TargetEmbeddedObjectReference>
					<TargetConnectableItemReference>
						<PackageName>{cdata("com.anylogic.libraries.processmodeling")}</PackageName>
						<ClassName>{cdata(tgt_cls)}</ClassName>
						<ItemName>{cdata(tgt_port)}</ItemName>
					</TargetConnectableItemReference>
					<Points>
						<Point><X>0</X><Y>0</Y></Point>
						<Point><X>{dx}</X><Y>{dy}</Y></Point>
					</Points>
				</Connector>"""


def rgb(hex_code: int) -> int:
    """Convert 0xRRGGBB to signed 32-bit ARGB int used by AnyLogic XML."""
    val = 0xFF000000 | (hex_code & 0xFFFFFF)
    return val - 0x100000000


def xml_rect(gen: IdGen, name: str, x: float, y: float, w: float, h: float, fill_color: int, line_color: int = -16777216, line_width: int = 1, fill_code: str | None = None, rotation_code: str | None = None) -> str:
    fill_code_xml = f"\n\t\t\t\t\t<FillColorCode>{cdata(fill_code)}</FillColorCode>" if fill_code else ""
    rot_code_xml = f"\n\t\t\t\t\t<RotationCode>{cdata(rotation_code)}</RotationCode>" if rotation_code else ""
    return f"""				<Rectangle>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>10</X><Y>10</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<EmbeddedIcon>false</EmbeddedIcon>
					<Z>0</Z>
					<ZHeight>0</ZHeight>
					<LineWidth>{line_width}</LineWidth>
					<LineColor>{line_color}</LineColor>
					<LineMaterial>null</LineMaterial>
					<LineStyle>SOLID</LineStyle>
					<Width>{w}</Width>
					<Height>{h}</Height>
					<Rotation>0.0</Rotation>{rot_code_xml}
					<FillColor>{fill_color}</FillColor>{fill_code_xml}
					<FillMaterial>null</FillMaterial>
				</Rectangle>"""


def xml_rounded_rect(gen: IdGen, name: str, x: float, y: float, w: float, h: float, arc: float, fill_color: int, line_color: int = -16777216, line_width: int = 1, fill_code: str | None = None, rotation_code: str | None = None) -> str:
    fill_code_xml = f"\n\t\t\t\t\t<FillColorCode>{cdata(fill_code)}</FillColorCode>" if fill_code else ""
    rot_code_xml = f"\n\t\t\t\t\t<RotationCode>{cdata(rotation_code)}</RotationCode>" if rotation_code else ""
    return f"""				<RoundedRectangle>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>10</X><Y>10</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<EmbeddedIcon>false</EmbeddedIcon>
					<Z>0</Z>
					<ZHeight>0</ZHeight>
					<LineWidth>{line_width}</LineWidth>
					<LineColor>{line_color}</LineColor>
					<LineMaterial>null</LineMaterial>
					<LineStyle>SOLID</LineStyle>
					<Width>{w}</Width>
					<Height>{h}</Height>
					<Rotation>0.0</Rotation>{rot_code_xml}
					<FillColor>{fill_color}</FillColor>{fill_code_xml}
					<FillMaterial>null</FillMaterial>
					<ArcRadius>{arc}</ArcRadius>
				</RoundedRectangle>"""


def xml_oval(gen: IdGen, name: str, x: float, y: float, rx: float, ry: float, fill_color: int, line_color: int = -16777216, line_width: int = 1, fill_code: str | None = None) -> str:
    fill_code_xml = f"\n\t\t\t\t\t<FillColorCode>{cdata(fill_code)}</FillColorCode>" if fill_code else ""
    return f"""				<Oval>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>0</X><Y>0</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<EmbeddedIcon>false</EmbeddedIcon>
					<Z>0</Z>
					<ZHeight>0</ZHeight>
					<LineWidth>{line_width}</LineWidth>
					<LineColor>{line_color}</LineColor>
					<LineMaterial>null</LineMaterial>
					<LineStyle>SOLID</LineStyle>
					<RadiusX>{rx}</RadiusX>
					<RadiusY>{ry}</RadiusY>
					<Rotation>0.0</Rotation>
					<FillColor>{fill_color}</FillColor>{fill_code_xml}
					<FillMaterial>null</FillMaterial>
				</Oval>"""


def xml_line(gen: IdGen, name: str, x: float, y: float, dx: float, dy: float, color: int, width: int = 1, style: str = "SOLID") -> str:
    return f"""				<Line>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>10</X><Y>0</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<EmbeddedIcon>false</EmbeddedIcon>
					<Z>0</Z>
					<ZHeight>0</ZHeight>
					<LineWidth>{width}</LineWidth>
					<LineColor>{color}</LineColor>
					<LineMaterial>null</LineMaterial>
					<LineStyle>{style}</LineStyle>
					<BeginArrowSize>1</BeginArrowSize>
					<BeginArrowStyle>0</BeginArrowStyle>
					<EndArrowSize>1</EndArrowSize>
					<EndArrowStyle>0</EndArrowStyle>
					<Dx>{dx}</Dx>
					<Dy>{dy}</Dy>
					<Dz>0</Dz>
				</Line>"""


def xml_path(gen: IdGen, name: str, x: float, y: float, length_x: float) -> str:
    return f"""						<Path>
							<Id>{gen.next()}</Id>
							<Name>{cdata(name)}</Name>
							<X>{x}</X><Y>{y}</Y>
							<Label><X>10</X><Y>0</Y></Label>
							<PublicFlag>true</PublicFlag>
							<PresentationFlag>true</PresentationFlag>
							<ShowLabel>false</ShowLabel>
							<DrawMode>SHAPE_DRAW_2D</DrawMode>
							<Z>0</Z>
							<LineColor>-7303024</LineColor>
							<LineMaterial>null</LineMaterial>
							<LineWidth>1</LineWidth>
							<PathType>dashedLine</PathType>
							<Width Class="UnitValue">
								<Value Class="Double">1</Value>
								<Unit Class="LengthUnits">METER</Unit>
							</Width>
							<Points>
								<Point><X>0</X><Y>0</Y><Z>0</Z></Point>
								<Point><X>-25</X><Y>0</Y><Z>0</Z></Point>
								<Point><X>25</X><Y>0</Y><Z>0</Z></Point>
								<Point><X>{length_x}</X><Y>0</Y><Z>0</Z></Point>
								<Point><X>{length_x - 25}</X><Y>0</Y><Z>0</Z></Point>
								<Point><X>{length_x + 25}</X><Y>0</Y><Z>0</Z></Point>
							</Points>
							<Bidirectional>true</Bidirectional>
							<SpeedLimit>false</SpeedLimit>
							<SpeedLimitValue Class="CodeUnitValue">
								<Code>{cdata("10.0")}</Code>
								<Unit Class="SpeedUnits">MPS</Unit>
							</SpeedLimitValue>
							<LimitNumberOfTransporters>false</LimitNumberOfTransporters>
							<LimitNumberOfTransportersValue>10</LimitNumberOfTransportersValue>
						</Path>"""


def xml_point_node(gen: IdGen, name: str, x: float, y: float) -> str:
    return f"""				<PointNode>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>10</X><Y>0</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<Z>0</Z>
					<FakeNode>false</FakeNode>
					<Lock>false</Lock>
					<Color>-12566464</Color>
					<Radius>1</Radius>
					<SpeedLimit>false</SpeedLimit>
					<SpeedLimitValue Class="UnitValue">
						<Value Class="Double">10</Value>
						<Unit Class="SpeedUnits">MPS</Unit>
					</SpeedLimitValue>
				</PointNode>"""


def xml_text(gen: IdGen, name: str, x: int, y: int, text: str, size: int = 12, style: int = 0, color: int = -16777216, text_code: str | None = None, align: str = "LEFT") -> str:
    tc_xml = f"\n\t\t\t\t\t<TextCode>{cdata(text_code)}</TextCode>" if text_code else ""
    return f"""				<Text>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>0</X><Y>-10</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<EmbeddedIcon>false</EmbeddedIcon>
					<Z>0</Z>
					<Rotation>0.0</Rotation>
					<Color>{color}</Color>
					<Text>{cdata(text)}</Text>{tc_xml}
					<Font>
						<Name>SansSerif</Name>
						<Size>{size}</Size>
						<Style>{style}</Style>
					</Font>
					<Alignment>{align}</Alignment>
				</Text>"""


def xml_exp_function(gen: IdGen, name: str, params: list[tuple[str, str]], body: str, x: int, y: int) -> str:
    p_xml = "\n".join(
        f"""					<Parameter>
						<Name>{cdata(pn)}</Name>
						<Type>{cdata(pt)}</Type>
					</Parameter>"""
        for pn, pt in params
    )
    return f"""				<Function AccessType="default" StaticFunction="false">
					<ReturnModificator>VOID</ReturnModificator>
					<ReturnType>{cdata("double")}</ReturnType>
					<Id>{gen.next()}</Id>
					<Name>{cdata(name)}</Name>
					<X>{x}</X><Y>{y}</Y>
					<Label><X>10</X><Y>0</Y></Label>
					<PublicFlag>false</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>true</ShowLabel>
{p_xml}
					<Body>{cdata(body)}</Body>
				</Function>"""


def build_exp_functions_code(csv_filename: str, is_sensitivity: bool) -> tuple[str, str]:
    if is_sensitivity:
        key_expr = 'String key = r.getCellName() + "|" + r.getScenarioName() + "|" + String.format(java.util.Locale.US, "%.2f", r.rateMultiplier);'
        header_line = '"sel,skenario,mult,n_rep,Wq_mean,Wq_ci95,Wq_p95_mean,W_mean,Lq_avg_mean,util_mean,overtime_s_mean,n_arrivals_mean"'
        console_hdr = '"Sel        | Skenario    | Mult | Rep | Wq_mean | Wq_p95 | W_mean | Lq_avg | Util  | Overtime"'
        row_fmt = 'String.format(java.util.Locale.US, "%s,%s,%.2f,%d,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.2f", parts[0], parts[1], Double.parseDouble(parts[2]), n, m[0], ci[0], m[1], m[2], m[3], m[4], m[5], m[6])'
        con_fmt = 'String.format(java.util.Locale.US, "%-10s | %-11s | %4.2f | %3d | %7.2f | %6.2f | %6.2f | %6.3f | %4.1f%% | %8.1f", parts[0], parts[1], Double.parseDouble(parts[2]), n, m[0], m[1], m[2], m[3], 100.0 * m[4], m[5])'
    else:
        key_expr = 'String key = r.getCellName() + "|" + r.getScenarioName();'
        header_line = '"sel,skenario,n_rep,Wq_mean,Wq_ci95,Wq_p95_mean,W_mean,Lq_avg_mean,util_mean,overtime_s_mean,n_arrivals_mean"'
        console_hdr = '"Sel        | Skenario    | Rep | Wq_mean | Wq_p95 | W_mean | Lq_avg | Util  | Overtime"'
        row_fmt = 'String.format(java.util.Locale.US, "%s,%s,%d,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%.2f", parts[0], parts[1], n, m[0], ci[0], m[1], m[2], m[3], m[4], m[5], m[6])'
        con_fmt = 'String.format(java.util.Locale.US, "%-10s | %-11s | %3d | %7.2f | %6.2f | %6.2f | %6.3f | %4.1f%% | %8.1f", parts[0], parts[1], n, m[0], m[1], m[2], m[3], 100.0 * m[4], m[5])'

    record_body = f"""{key_expr}
java.util.ArrayList<double[]> list = statsMap.get(key);
if (list == null) {{
    list = new java.util.ArrayList<double[]>();
    statsMap.put(key, list);
}}
list.add(new double[] {{
    r.wqMean,
    r.wqP95,
    r.wMean,
    r.lqAvg,
    r.utilMean,
    r.overtimeS,
    (double) r.nArrivalsAll
}});"""

    export_body = f"""traceln("========================================================================================");
traceln("RINGKASAN HASIL ANYLOGIC: {csv_filename}");
traceln({console_hdr});
traceln("----------------------------------------------------------------------------------------");
StringBuilder csv = new StringBuilder();
csv.append({header_line}).append("\\n");
for (java.util.Map.Entry<String, java.util.ArrayList<double[]>> entry : statsMap.entrySet()) {{
    String[] parts = entry.getKey().split("\\\\|");
    java.util.ArrayList<double[]> rows = entry.getValue();
    int n = rows.size();
    double[] m = new double[7];
    double[] ci = new double[7];
    for (int k = 0; k < 7; k++) {{
        double sum = 0.0;
        int valid = 0;
        for (double[] row : rows) {{
            if (!Double.isNaN(row[k])) {{ sum += row[k]; valid++; }}
        }}
        m[k] = valid > 0 ? sum / valid : Double.NaN;
        if (valid > 1) {{
            double ss = 0.0;
            for (double[] row : rows) {{
                if (!Double.isNaN(row[k])) {{
                    double d = row[k] - m[k];
                    ss += d * d;
                }}
            }}
            double sd = Math.sqrt(ss / (valid - 1));
            ci[k] = 1.96 * sd / Math.sqrt(valid);
        }} else {{
            ci[k] = Double.NaN;
        }}
    }}
    traceln({con_fmt});
    csv.append({row_fmt}).append("\\n");
}}
traceln("========================================================================================");
try {{
    java.io.PrintWriter pw = new java.io.PrintWriter(new java.io.FileWriter("{csv_filename}"));
    pw.print(csv.toString());
    pw.close();
    traceln("File CSV berhasil ditulis: " + new java.io.File("{csv_filename}").getAbsolutePath());
}} catch (Exception e) {{
    traceln("Gagal menulis CSV: " + e.getMessage());
}}"""
    return record_body, export_body


def xml_param_variation_exp(
    gen: IdGen,
    main_class_id: int,
    param_ids: list[int],
    exp_name: str,
    title: str,
    variations: list[tuple[str, str, str, str]],
    csv_filename: str,
    is_sensitivity: bool,
    number_of_runs: int,
) -> str:
    """variations matches param_ids order: (type, expr_or_from, to, step)."""
    freeform_xml = "\n".join(
        f"""			<FreeformParamValue>
				<Id>{pid}</Id>
			</FreeformParamValue>"""
        for pid in param_ids
    )
    range_parts = []
    for pid, (vtype, v1, v2, v3) in zip(param_ids, variations):
        if vtype == "FIXED":
            range_parts.append(f"""			<RangeVariationParamValue>
				<Id>{pid}</Id>
				<Type>FIXED</Type>
				<Expression Class="CodeValue">
					<Code>{cdata(v1)}</Code>
				</Expression>
			</RangeVariationParamValue>""")
        else:
            range_parts.append(f"""			<RangeVariationParamValue>
				<Id>{pid}</Id>
				<Type>RANGE</Type>
				<From Class="CodeValue">
					<Code>{cdata(v1)}</Code>
				</From>
				<To Class="CodeValue">
					<Code>{cdata(v2)}</Code>
				</To>
				<Step Class="CodeValue">
					<Code>{cdata(v3)}</Code>
				</Step>
			</RangeVariationParamValue>""")

    rec_body, exp_body = build_exp_functions_code(csv_filename, is_sensitivity)
    desc = (
        f"Eksperimen {exp_name} untuk model gerbang tap-out Karcis vs RFID. "
        f"Total iterasi: {number_of_runs}. Hasil dicetak ke Console dan diekspor ke {csv_filename}. "
        f"Untuk mengubah jumlah replikasi, ubah rentang parameter repIndex (To = N_rep - 1)."
    )
    return f"""		<!--   =========   Parameter Variation Experiment   ========  -->
		<ParamVariationExperiment ActiveObjectClassId="{main_class_id}">
			<Id>{gen.next()}</Id>
			<Name>{cdata(exp_name)}</Name>
			<Description>{cdata(desc)}</Description>
			<ClientAreaTopLeft><X>0</X><Y>0</Y></ClientAreaTopLeft>
			<Import>{cdata("import java.util.*; import java.io.*;")}</Import>
			<CommandLineArguments />
			<MaximumMemory>512</MaximumMemory>
			<RandomNumberGenerationType>randomSeed</RandomNumberGenerationType>
			<CustomGeneratorCode>new Random()</CustomGeneratorCode>
			<BeforeEachExperimentRunCode>{cdata("completedRuns = 0;\nstatsMap.clear();")}</BeforeEachExperimentRunCode>
			<AfterSimulationRunCode>{cdata("synchronized (this) {\n    recordRun(root);\n    completedRuns++;\n    if (completedRuns >= getMaximumIterations()) {\n        printAndExportSummary();\n    }\n}")}</AfterSimulationRunCode>
			<SeedValue>20261006</SeedValue>
			<SelectionModeForSimultaneousEvents>LIFO</SelectionModeForSimultaneousEvents>
			<VmArgs />
			<LoadRootFromSnapshot>false</LoadRootFromSnapshot>
			<Variables>
{xml_plain_var(gen, "completedRuns", "int", "0", -200, 120)}
{xml_plain_var(gen, "statsMap", "java.util.LinkedHashMap<String, java.util.ArrayList<double[]>>", "new java.util.LinkedHashMap<>()", -200, 160)}
			</Variables>
			<Functions>
{xml_exp_function(gen, "recordRun", [("r", "Main")], rec_body, -200, 220)}
{xml_exp_function(gen, "printAndExportSummary", [], exp_body, -200, 260)}
			</Functions>
			<Presentation>
{xml_rect(gen, "expBg", 0, 0, 1000, 110, -15911076, -15911076, 0)}
{xml_text(gen, "expTitle", 40, 26, title, 22, 1, -1)}
{xml_text(gen, "expSub", 40, 62, f"Total run: {number_of_runs} | Output: AnyLogic Console & {csv_filename}", 13, 0, -1643792)}
{xml_text(gen, "expProgress", 40, 150, "Progress", 15, 1, -16777216, "String.format(\"Progress: %d / %d run selesai (%.1f%%)\", completedRuns, getMaximumIterations(), 100.0 * completedRuns / Math.max(1, getMaximumIterations()))")}
{xml_text(gen, "expGuide", 40, 195, "Petunjuk:\n1. Klik tombol Run (ikon Play) untuk menjalankan seluruh variasi & replikasi secara paralel.\n2. Ubah jumlah replikasi lewat Properties -> Parameters -> repIndex (From=0, To=N_rep-1, Step=1).\n3. Setelah seluruh run selesai, tabel ringkasan (rata-rata & CI 95%) otomatis muncul di Console dan tersimpan ke file CSV.\n\nIndeks Sel: 0=Selasa-S1, 1=Selasa-S2, 2=Selasa-S3, 3=Rabu-S1, 4=Rabu-S2, 5=Rabu-S3\nIndeks Skenario: 0=As-Is, 1=Full RFID, 2=Full Karcis", 12, 0, -12566464)}
			</Presentation>
			<AllowParallelEvaluations>true</AllowParallelEvaluations>
			<UseFreeformParameters>false</UseFreeformParameters>
			<NumberOfRuns>{number_of_runs}</NumberOfRuns>
{freeform_xml}
{chr(10).join(range_parts)}
			<ModelTimeProperties>
				<StopOption><![CDATA[Never]]></StopOption>
				<InitialDate><![CDATA[1796947200000]]></InitialDate>
				<InitialTime><![CDATA[0.0]]></InitialTime>
				<FinalDate><![CDATA[1796950800000]]></FinalDate>
				<FinalTime><![CDATA[3600.0]]></FinalTime>
			</ModelTimeProperties>
			<PresentationProperties>
				<EnableZoomAndPanning>true</EnableZoomAndPanning>
				<Title>{cdata(f"TapOutModel : {exp_name}")}</Title>
				<EnableDeveloperPanel>true</EnableDeveloperPanel>
				<ShowDeveloperPanelOnStart>false</ShowDeveloperPanelOnStart>
			</PresentationProperties>
			<ReplicationsProperties>
				<UseReplication>false</UseReplication>
				<FixedReplicationsNumber>true</FixedReplicationsNumber>
				<ReplicationPerIteration>10</ReplicationPerIteration>
				<MinimumReplication>2</MinimumReplication>
				<MaximumReplication>10</MaximumReplication>
				<ConfidenceLevel>LEVEL_95</ConfidenceLevel>
				<ErrorPercent>0.5</ErrorPercent>
				<ExpressionForConfidenceComputation>0</ExpressionForConfidenceComputation>
			</ReplicationsProperties>
		</ParamVariationExperiment>"""


def build_alp(cells: list[dict], models: dict) -> str:
    gen = IdGen(1797000000001)

    model_id = gen.next()
    vehicle_class_id = gen.next()
    vehicle_level_id = gen.next()
    vehicle_conn_id = gen.next()

    main_class_id = gen.next()
    main_level_id = gen.next()
    main_conn_id = gen.next()

    # 7 Main parameter IDs
    pid_cell = gen.next()
    pid_scen = gen.next()
    pid_mult = gen.next()
    pid_dur = gen.next()
    pid_thr = gen.next()
    pid_initq = gen.next()
    pid_rep = gen.next()
    param_ids = [pid_cell, pid_scen, pid_mult, pid_dur, pid_thr, pid_initq, pid_rep]

    main_additional_code = build_main_additional_code(cells, models)

    # Embedded PML blocks inside Main (clean horizontal flowchart layout)
    emb_source = xml_embedded_pml(
        gen, "sourceArrivals", "Source", "1412336242928", 60, 195, -20,
        [
            ("arrivalType", "", None),
            ("rate", "getArrivalRatePerSecond()", "PER_SECOND"),
            ("interarrivalTime", "", None),
            ("rateSchedule", "", None),
            ("arrivalSchedule", "", None),
            ("modifyRate", "", None),
            ("rateExpression", "", None),
            ("entitiesPerArrival", "", None),
            ("limitArrivals", "", None),
            ("maxArrivals", "", None),
            ("newEntity", "new Vehicle()", None),
            ("onAtExit", "onVehicleArrive(agent);", None),
            ("onExit", "", None),
            ("multipleEntitiesPerArrival", "", None),
        ],
    )
    emb_select = xml_embedded_pml(
        gen, "selectLane", "SelectOutput5", "1412336243132", 160, 185, -25,
        [
            ("type", "self.TYPE_CONDITIONS", None),
            ("condition1", "agent.laneIdx == 0", None),
            ("condition2", "agent.laneIdx == 1", None),
            ("condition3", "true", None),
            ("condition4", "false", None),
            ("probability1", "", None),
            ("probability2", "", None),
            ("probability3", "", None),
            ("probability4", "", None),
            ("probability5", "", None),
        ],
    )
    emb_q1 = xml_embedded_pml(gen, "queueLane1", "Queue", "1412336242932", 260, 132, -12, [("capacity", "", None), ("maximumCapacity", "true", None), ("entityLocation", "pathQueue1", None)])
    emb_d1 = xml_embedded_pml(gen, "delayLane1", "Delay", "1412336242930", 360, 132, -12, [("capacity", "1", None), ("maximumCapacity", "false", None), ("delayTime", "agent.serviceTime", "SECOND"), ("entityLocation", "nodeGate1", None), ("onEnter", "agent.serviceStartTime = time();", None)])
    emb_q2 = xml_embedded_pml(gen, "queueLane2", "Queue", "1412336242932", 260, 195, -12, [("capacity", "", None), ("maximumCapacity", "true", None), ("entityLocation", "pathQueue2", None)])
    emb_d2 = xml_embedded_pml(gen, "delayLane2", "Delay", "1412336242930", 360, 195, -12, [("capacity", "1", None), ("maximumCapacity", "false", None), ("delayTime", "agent.serviceTime", "SECOND"), ("entityLocation", "nodeGate2", None), ("onEnter", "agent.serviceStartTime = time();", None)])
    emb_q3 = xml_embedded_pml(gen, "queueLane3", "Queue", "1412336242932", 260, 258, -12, [("capacity", "", None), ("maximumCapacity", "true", None), ("entityLocation", "pathQueue3", None)])
    emb_d3 = xml_embedded_pml(gen, "delayLane3", "Delay", "1412336242930", 360, 258, -12, [("capacity", "1", None), ("maximumCapacity", "false", None), ("delayTime", "agent.serviceTime", "SECOND"), ("entityLocation", "nodeGate3", None), ("onEnter", "agent.serviceStartTime = time();", None)])
    emb_sink = xml_embedded_pml(gen, "sinkExit", "Sink", "1412336242929", 470, 195, -20, [("onEnter", "onVehicleExit(agent);", None), ("destroyEntity", "true", None)])

    connectors = "\n".join([
        xml_connector(gen, "connSrcSel", "sourceArrivals", "Source", "out", "selectLane", "SelectOutput5", "in", 90, 205, 70, 0),
        xml_connector(gen, "connSelQ1", "selectLane", "SelectOutput5", "out1", "queueLane1", "Queue", "in", 180, 195, 80, -43),
        xml_connector(gen, "connQ1D1", "queueLane1", "Queue", "out", "delayLane1", "Delay", "in", 300, 152, 60, 0),
        xml_connector(gen, "connD1Sink", "delayLane1", "Delay", "out", "sinkExit", "Sink", "in", 400, 152, 70, 53),
        xml_connector(gen, "connSelQ2", "selectLane", "SelectOutput5", "out2", "queueLane2", "Queue", "in", 180, 205, 80, 10),
        xml_connector(gen, "connQ2D2", "queueLane2", "Queue", "out", "delayLane2", "Delay", "in", 300, 215, 60, 0),
        xml_connector(gen, "connD2Sink", "delayLane2", "Delay", "out", "sinkExit", "Sink", "in", 400, 215, 70, -10),
        xml_connector(gen, "connSelQ3", "selectLane", "SelectOutput5", "out3", "queueLane3", "Queue", "in", 180, 215, 80, 63),
        xml_connector(gen, "connQ3D3", "queueLane3", "Queue", "out", "delayLane3", "Delay", "in", 300, 278, 60, 0),
        xml_connector(gen, "connD3Sink", "delayLane3", "Delay", "out", "sinkExit", "Sink", "in", 400, 278, 70, -73),
    ])

    main_vars = "\n".join([
        xml_param_var(gen, pid_cell, "cellIndex", "int", "2", -200, 60),
        xml_param_var(gen, pid_scen, "scenarioIndex", "int", "0", -200, 90),
        xml_param_var(gen, pid_mult, "rateMultiplier", "double", "1.0", -200, 120),
        xml_param_var(gen, pid_dur, "sessionDuration", "double", "3600.0", -200, 150),
        xml_param_var(gen, pid_thr, "waitThreshold", "double", "60.0", -200, 180),
        xml_param_var(gen, pid_initq, "initialQueue", "int", "0", -200, 210),
        xml_param_var(gen, pid_rep, "repIndex", "int", "0", -200, 240),
        xml_plain_var(gen, "arrivalsClosed", "boolean", "false", -200, 290),
        xml_plain_var(gen, "metricsFinalized", "boolean", "false", -200, 320),
        xml_plain_var(gen, "nArrivalsAll", "int", "0", -200, 350),
        xml_plain_var(gen, "nServedInWindow", "int", "0", -200, 380),
        xml_plain_var(gen, "wqMean", "double", "0.0", -200, 410),
        xml_plain_var(gen, "wqP95", "double", "0.0", -200, 440),
        xml_plain_var(gen, "wqMax", "double", "0.0", -200, 470),
        xml_plain_var(gen, "pWaitGt0", "double", "0.0", -200, 500),
        xml_plain_var(gen, "pWaitGtThr", "double", "0.0", -200, 530),
        xml_plain_var(gen, "wMean", "double", "0.0", -200, 560),
        xml_plain_var(gen, "wP95", "double", "0.0", -200, 590),
        xml_plain_var(gen, "lqAvg", "double", "0.0", -200, 620),
        xml_plain_var(gen, "lqMax", "double", "0.0", -200, 650),
        xml_plain_var(gen, "utilMean", "double", "0.0", -200, 680),
        xml_plain_var(gen, "loadMean", "double", "0.0", -200, 710),
        xml_plain_var(gen, "overtimeS", "double", "0.0", -200, 740),
        xml_plain_var(gen, "wqMeanKarcis", "double", "Double.NaN", -200, 770),
        xml_plain_var(gen, "wqMeanRfid", "double", "Double.NaN", -200, 800),
        xml_plain_var(gen, "utilKarcis", "double", "Double.NaN", -200, 830),
        xml_plain_var(gen, "utilRfid", "double", "Double.NaN", -200, 860),
        xml_plain_var(gen, "lqAvgKarcis", "double", "Double.NaN", -200, 890),
        xml_plain_var(gen, "lqAvgRfid", "double", "Double.NaN", -200, 920),
    ])

    converters_xml = "\n".join(f"\t<Uuid>{u}</Uuid>" for u in CONVERTERS_UUIDS)

    # Interactive SimulationExperiment controls (bound to double vars, cast to int for cellIndex/scenarioIndex)
    sim_exp_id = gen.next()
    scen_comp_xml = xml_param_variation_exp(
        gen,
        main_class_id,
        param_ids,
        "ScenarioComparison",
        "Perbandingan Skenario (As-Is vs Full RFID vs Full Karcis)",
        [
            ("RANGE", "0", "5", "1"),       # cellIndex: 6 cells
            ("RANGE", "0", "2", "1"),       # scenarioIndex: 3 scenarios
            ("FIXED", "1.0", "", ""),       # rateMultiplier
            ("FIXED", "3600.0", "", ""),    # sessionDuration
            ("FIXED", "60.0", "", ""),      # waitThreshold
            ("FIXED", "0", "", ""),         # initialQueue
            ("RANGE", "0", "49", "1"),      # repIndex: 50 replications
        ],
        "hasil_anylogic_skenario.csv",
        is_sensitivity=False,
        number_of_runs=6 * 3 * 50,
    )
    sens_exp_xml = xml_param_variation_exp(
        gen,
        main_class_id,
        param_ids,
        "SensitivityAnalysis",
        "Analisis Sensitivitas Laju Kedatangan (0.8x - 1.6x)",
        [
            ("FIXED", "2", "", ""),         # cellIndex: Selasa-S3 (default)
            ("RANGE", "0", "2", "1"),       # scenarioIndex: 3 scenarios
            ("RANGE", "0.8", "1.6", "0.2"), # rateMultiplier: 5 levels
            ("FIXED", "3600.0", "", ""),    # sessionDuration
            ("FIXED", "60.0", "", ""),      # waitThreshold
            ("FIXED", "0", "", ""),         # initialQueue
            ("RANGE", "0", "29", "1"),      # repIndex: 30 replications
        ],
        "hasil_anylogic_sensitivitas.csv",
        is_sensitivity=True,
        number_of_runs=3 * 5 * 30,
    )

    alp = f"""<?xml version="1.0" encoding="UTF-8"?>
<!--
*************************************************
	         AnyLogic Project File
*************************************************
-->
<AnyLogicWorkspace WorkspaceVersion="1.9" AnyLogicVersion="8.9.10.202609241721" AlpVersion="8.9.10">
<Model>
	<Id>{model_id}</Id>
	<Name>{cdata("TapOutModel")}</Name>
	<Description>{cdata("Model Discrete Event Simulation gerbang keluar (tap-out) Karcis vs RFID yang dikonversi dari Simod-UAS-Model-Tap-Out (tap_out_simpy.py) beserta parameter & distribusi hasil fitting.")}</Description>
	<EngineVersion>6</EngineVersion>
	<JavaPackageName>{cdata("tapoutmodel")}</JavaPackageName>
	<ModelTimeUnit>{cdata("Second")}</ModelTimeUnit>
	<Folders>
	</Folders>
	<ActiveObjectClasses>
		<!--   =========   Active Object Class: Vehicle   ========  -->
		<ActiveObjectClass>
			<Id>{vehicle_class_id}</Id>
			<Name>{cdata("Vehicle")}</Name>
			<Generic>false</Generic>
			<GenericParameter>
				<Id>{gen.next()}</Id>
				<Name>{cdata("vehicleGenericParam")}</Name>
				<GenericParameterValue Class="CodeValue">
					<Code>{cdata("T extends Agent")}</Code>
				</GenericParameterValue>
				<GenericParameterLabel>{cdata("Generic parameter:")}</GenericParameterLabel>
			</GenericParameter>
			<FlowChartsUsage>ENTITY</FlowChartsUsage>
			<SamplesToKeep>100</SamplesToKeep>
			<LimitNumberOfArrayElements>false</LimitNumberOfArrayElements>
			<ElementsLimitValue>100</ElementsLimitValue>
			<MakeDefaultViewArea>true</MakeDefaultViewArea>
			<SceneGridColor/>
			<SceneBackgroundColor>-4144960</SceneBackgroundColor>
			<EnvironmentResourceRef></EnvironmentResourceRef>
			<EnvironmentType>NONE</EnvironmentType>
			<EnvironmentRotationX>0</EnvironmentRotationX>
			<EnvironmentRotationY>0</EnvironmentRotationY>
			<EnvironmentRotationZ>0</EnvironmentRotationZ>
			<EnvironmentIntensity>1</EnvironmentIntensity>
			<AgentProperties>
				<EnvironmentDefinesInitialLocation>true</EnvironmentDefinesInitialLocation>
				<RotateAnimationTowardsMovement>true</RotateAnimationTowardsMovement>
				<RotateAnimationVertically>false</RotateAnimationVertically>
				<VelocityCode Class="CodeUnitValue">
					<Code>{cdata("10")}</Code>
					<Unit Class="SpeedUnits">{cdata("MPS")}</Unit>
				</VelocityCode>
				<MessageType>{cdata("Object")}</MessageType>
				<PhysicalLength Class="CodeUnitValue">
					<Code>{cdata("2.6")}</Code>
					<Unit Class="LengthUnits">{cdata("METER")}</Unit>
				</PhysicalLength>
				<PhysicalWidth Class="CodeUnitValue">
					<Code>{cdata("1.4")}</Code>
					<Unit Class="LengthUnits">{cdata("METER")}</Unit>
				</PhysicalWidth>
				<PhysicalHeight Class="CodeUnitValue">
					<Code>{cdata("1.5")}</Code>
					<Unit Class="LengthUnits">{cdata("METER")}</Unit>
				</PhysicalHeight>
			</AgentProperties>
			<EnvironmentProperties>
				<EnableSteps>false</EnableSteps>
				<StepDurationCode Class="CodeUnitValue">
					<Code>{cdata("1.0")}</Code>
					<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
				</StepDurationCode>
				<SpaceType>CONTINUOUS</SpaceType>
				<WidthCode>{cdata("500")}</WidthCode>
				<HeightCode>{cdata("500")}</HeightCode>
				<ZHeightCode>{cdata("0")}</ZHeightCode>
				<ColumnsCountCode>{cdata("100")}</ColumnsCountCode>
				<RowsCountCode>{cdata("100")}</RowsCountCode>
				<NeigborhoodType>MOORE</NeigborhoodType>
				<LayoutType>USER_DEF</LayoutType>
				<NetworkType>USER_DEF</NetworkType>
				<ConnectionsPerAgentCode>{cdata("2")}</ConnectionsPerAgentCode>
				<ConnectionsRangeCode>{cdata("50")}</ConnectionsRangeCode>
				<NeighborLinkFractionCode>{cdata("0.95")}</NeighborLinkFractionCode>
				<MCode>{cdata("10")}</MCode>
				<LineStyle>SOLID</LineStyle>
				<LineWidth>1</LineWidth>
				<LineColor>-16777216</LineColor>
				<LineZOrder>UNDER_AGENTS</LineZOrder>
				<LineArrow>NONE</LineArrow>
				<LineArrowPosition>END</LineArrowPosition>
			</EnvironmentProperties>
			<DatasetsCreationProperties>
				<AutoCreate>true</AutoCreate>
				<Id>{gen.next()}</Id>
				<OccurrenceAtTime>true</OccurrenceAtTime>
				<OccurrenceDate>1796976000000</OccurrenceDate>
				<OccurrenceTime Class="CodeUnitValue">
					<Code>{cdata("0")}</Code>
					<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
				</OccurrenceTime>
				<RecurrenceCode Class="CodeUnitValue">
					<Code>{cdata("1")}</Code>
					<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
				</RecurrenceCode>
			</DatasetsCreationProperties>
			<ScaleRuler>
				<Id>{gen.next()}</Id>
				<Name>{cdata("scale")}</Name>
				<X>0</X><Y>-150</Y>
				<PublicFlag>false</PublicFlag>
				<PresentationFlag>false</PresentationFlag>
				<ShowLabel>false</ShowLabel>
				<DrawMode>SHAPE_DRAW_2D3D</DrawMode>
				<Length>100</Length>
				<Rotation>0</Rotation>
				<ScaleType>BASED_ON_LENGTH</ScaleType>
				<ModelLength>10</ModelLength>
				<LengthUnits>METER</LengthUnits>
				<Scale>10</Scale>
				<InheritedFromParentAgentType>true</InheritedFromParentAgentType>
			</ScaleRuler>
			<CurrentLevel>{vehicle_level_id}</CurrentLevel>
			<ConnectionsId>{vehicle_conn_id}</ConnectionsId>
			<Variables>
{xml_plain_var(gen, "arrivalTime", "double", "0.0", 50, 50)}
{xml_plain_var(gen, "serviceStartTime", "double", "0.0", 50, 80)}
{xml_plain_var(gen, "serviceTime", "double", "0.0", 50, 110)}
{xml_plain_var(gen, "isRfid", "boolean", "false", 50, 140)}
{xml_plain_var(gen, "laneIdx", "int", "0", 50, 170)}
			</Variables>
			<AgentLinks>
				<AgentLink>
					<Id>{vehicle_conn_id}</Id>
					<Name>{cdata("connections")}</Name>
					<X>50</X><Y>-50</Y>
					<Label><X>15</X><Y>0</Y></Label>
					<PublicFlag>false</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>true</ShowLabel>
					<HandleReceiveInConnections>false</HandleReceiveInConnections>
					<AgentLinkType>COLLECTION_OF_LINKS</AgentLinkType>
					<AgentLinkBidirectional>true</AgentLinkBidirectional>
					<MessageType>{cdata("Object")}</MessageType>
					<LineStyle>SOLID</LineStyle>
					<LineWidth>1</LineWidth>
					<LineColor>-16777216</LineColor>
					<LineZOrder>UNDER_AGENTS</LineZOrder>
					<LineArrow>NONE</LineArrow>
					<LineArrowPosition>END</LineArrowPosition>
				</AgentLink>
			</AgentLinks>
			<Presentation>
				<Level>
					<Id>{vehicle_level_id}</Id>
					<Name>{cdata("level")}</Name>
					<X>0</X><Y>0</Y>
					<Label><X>10</X><Y>0</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<Z>0</Z>
					<LevelVisibility>DIM_NON_CURRENT</LevelVisibility>
					<Presentation>
{xml_rect(gen, "tireFL", 3, -6, 5, 2, rgb(0x0F172A), rgb(0x0F172A), 0)}
{xml_rect(gen, "tireFR", 3, 4, 5, 2, rgb(0x0F172A), rgb(0x0F172A), 0)}
{xml_rect(gen, "tireRL", -8, -6, 5, 2, rgb(0x0F172A), rgb(0x0F172A), 0)}
{xml_rect(gen, "tireRR", -8, 4, 5, 2, rgb(0x0F172A), rgb(0x0F172A), 0)}
{xml_rounded_rect(gen, "vehicleChassis", -11, -5, 22, 10, 3, rgb(0xF97316), rgb(0x1E293B), 1, "isRfid ? new java.awt.Color(0x25, 0x63, 0xEB) : new java.awt.Color(0xF9, 0x73, 0x16)")}
{xml_rect(gen, "windshieldFront", 2, -4, 4, 8, rgb(0x1E293B), rgb(0x0F172A), 0)}
{xml_rect(gen, "windshieldRear", -8, -4, 3, 8, rgb(0x334155), rgb(0x0F172A), 0)}
{xml_rounded_rect(gen, "vehicleRoof", -5, -3.5, 7, 7, 2, rgb(0xFDBA74), rgb(0x1E293B), 0, "isRfid ? new java.awt.Color(0x60, 0xA5, 0xFA) : new java.awt.Color(0xFD, 0xBA, 0x74)")}
{xml_rect(gen, "headlightL", 9.5, -4, 1.5, 2, rgb(0xFEF08A), rgb(0xFEF08A), 0)}
{xml_rect(gen, "headlightR", 9.5, 2, 1.5, 2, rgb(0xFEF08A), rgb(0xFEF08A), 0)}
{xml_rect(gen, "taillightL", -11.5, -4, 1.5, 2, rgb(0xEF4444), rgb(0xEF4444), 0)}
{xml_rect(gen, "taillightR", -11.5, 2, 1.5, 2, rgb(0xEF4444), rgb(0xEF4444), 0)}
					</Presentation>
				</Level>
			</Presentation>
		</ActiveObjectClass>

		<!--   =========   Active Object Class: Main   ========  -->
		<ActiveObjectClass>
			<Id>{main_class_id}</Id>
			<Name>{cdata("Main")}</Name>
			<Import>{cdata("import java.util.*; import java.io.*;")}</Import>
			<StartupCode>{cdata("if (initialQueue > 0) {\n    sourceArrivals.inject(initialQueue);\n}")}</StartupCode>
			<AdditionalClassCode>{cdata(main_additional_code)}</AdditionalClassCode>
			<Generic>false</Generic>
			<GenericParameter>
				<Id>{gen.next()}</Id>
				<Name>{cdata("mainGenericParam")}</Name>
				<GenericParameterValue Class="CodeValue">
					<Code>{cdata("T extends Agent")}</Code>
				</GenericParameterValue>
				<GenericParameterLabel>{cdata("Generic parameter:")}</GenericParameterLabel>
			</GenericParameter>
			<FlowChartsUsage>ENTITY</FlowChartsUsage>
			<SamplesToKeep>100</SamplesToKeep>
			<LimitNumberOfArrayElements>false</LimitNumberOfArrayElements>
			<ElementsLimitValue>100</ElementsLimitValue>
			<MakeDefaultViewArea>true</MakeDefaultViewArea>
			<SceneGridColor/>
			<SceneBackgroundColor>-4144960</SceneBackgroundColor>
			<EnvironmentResourceRef></EnvironmentResourceRef>
			<EnvironmentType>NONE</EnvironmentType>
			<EnvironmentRotationX>0</EnvironmentRotationX>
			<EnvironmentRotationY>0</EnvironmentRotationY>
			<EnvironmentRotationZ>0</EnvironmentRotationZ>
			<EnvironmentIntensity>1</EnvironmentIntensity>
			<AgentProperties>
				<EnvironmentDefinesInitialLocation>true</EnvironmentDefinesInitialLocation>
				<RotateAnimationTowardsMovement>true</RotateAnimationTowardsMovement>
				<RotateAnimationVertically>false</RotateAnimationVertically>
				<VelocityCode Class="CodeUnitValue">
					<Code>{cdata("10")}</Code>
					<Unit Class="SpeedUnits">{cdata("MPS")}</Unit>
				</VelocityCode>
				<MessageType>{cdata("Object")}</MessageType>
				<PhysicalLength Class="CodeUnitValue">
					<Code>{cdata("1")}</Code>
					<Unit Class="LengthUnits">{cdata("METER")}</Unit>
				</PhysicalLength>
				<PhysicalWidth Class="CodeUnitValue">
					<Code>{cdata("1")}</Code>
					<Unit Class="LengthUnits">{cdata("METER")}</Unit>
				</PhysicalWidth>
				<PhysicalHeight Class="CodeUnitValue">
					<Code>{cdata("1")}</Code>
					<Unit Class="LengthUnits">{cdata("METER")}</Unit>
				</PhysicalHeight>
			</AgentProperties>
			<EnvironmentProperties>
				<EnableSteps>false</EnableSteps>
				<StepDurationCode Class="CodeUnitValue">
					<Code>{cdata("1.0")}</Code>
					<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
				</StepDurationCode>
				<SpaceType>CONTINUOUS</SpaceType>
				<WidthCode>{cdata("500")}</WidthCode>
				<HeightCode>{cdata("500")}</HeightCode>
				<ZHeightCode>{cdata("0")}</ZHeightCode>
				<ColumnsCountCode>{cdata("100")}</ColumnsCountCode>
				<RowsCountCode>{cdata("100")}</RowsCountCode>
				<NeigborhoodType>MOORE</NeigborhoodType>
				<LayoutType>USER_DEF</LayoutType>
				<NetworkType>USER_DEF</NetworkType>
				<ConnectionsPerAgentCode>{cdata("2")}</ConnectionsPerAgentCode>
				<ConnectionsRangeCode>{cdata("50")}</ConnectionsRangeCode>
				<NeighborLinkFractionCode>{cdata("0.95")}</NeighborLinkFractionCode>
				<MCode>{cdata("10")}</MCode>
				<LineStyle>SOLID</LineStyle>
				<LineWidth>1</LineWidth>
				<LineColor>-16777216</LineColor>
				<LineZOrder>UNDER_AGENTS</LineZOrder>
				<LineArrow>NONE</LineArrow>
				<LineArrowPosition>END</LineArrowPosition>
			</EnvironmentProperties>
			<DatasetsCreationProperties>
				<AutoCreate>true</AutoCreate>
				<Id>{gen.next()}</Id>
				<OccurrenceAtTime>true</OccurrenceAtTime>
				<OccurrenceDate>1796976000000</OccurrenceDate>
				<OccurrenceTime Class="CodeUnitValue">
					<Code>{cdata("0")}</Code>
					<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
				</OccurrenceTime>
				<RecurrenceCode Class="CodeUnitValue">
					<Code>{cdata("1")}</Code>
					<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
				</RecurrenceCode>
			</DatasetsCreationProperties>
			<ScaleRuler>
				<Id>{gen.next()}</Id>
				<Name>{cdata("scale")}</Name>
				<X>0</X><Y>-150</Y>
				<PublicFlag>false</PublicFlag>
				<PresentationFlag>false</PresentationFlag>
				<ShowLabel>false</ShowLabel>
				<DrawMode>SHAPE_DRAW_2D3D</DrawMode>
				<Length>100</Length>
				<Rotation>0</Rotation>
				<ScaleType>BASED_ON_LENGTH</ScaleType>
				<ModelLength>10</ModelLength>
				<LengthUnits>METER</LengthUnits>
				<Scale>10</Scale>
				<InheritedFromParentAgentType>true</InheritedFromParentAgentType>
			</ScaleRuler>
			<CurrentLevel>{main_level_id}</CurrentLevel>
			<ConnectionsId>{main_conn_id}</ConnectionsId>
			<Variables>
{main_vars}
			</Variables>
			<Connectors>
{connectors}
			</Connectors>
			<Events>
				<Event>
					<Id>{gen.next()}</Id>
					<Name>{cdata("stopArrivalsEvent")}</Name>
					<X>60</X><Y>312</Y>
					<Label><X>10</X><Y>0</Y></Label>
					<PublicFlag>false</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>true</ShowLabel>
					<Properties TriggerType="timeout" Mode="occuresOnce">
						<Timeout Class="CodeUnitValue">
							<Code>{cdata("sessionDuration")}</Code>
							<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
						</Timeout>
						<Rate Class="CodeUnitValue">
							<Code>{cdata("1")}</Code>
							<Unit Class="RateUnits">{cdata("PER_SECOND")}</Unit>
						</Rate>
						<Id>{gen.next()}</Id>
						<OccurrenceAtTime>true</OccurrenceAtTime>
						<OccurrenceDate>1796976000000</OccurrenceDate>
						<OccurrenceTime Class="CodeUnitValue">
							<Code>{cdata("sessionDuration")}</Code>
							<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
						</OccurrenceTime>
						<RecurrenceCode Class="CodeUnitValue">
							<Code>{cdata("1")}</Code>
							<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
						</RecurrenceCode>
						<Condition>{cdata("false")}</Condition>
					</Properties>
					<Action>{cdata("arrivalsClosed = true;\nsourceArrivals.set_rate(0.0, PER_SECOND);\ncheckDrainComplete();")}</Action>
				</Event>
			</Events>
			<AgentLinks>
				<AgentLink>
					<Id>{main_conn_id}</Id>
					<Name>{cdata("connections")}</Name>
					<X>50</X><Y>-50</Y>
					<Label><X>15</X><Y>0</Y></Label>
					<PublicFlag>false</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>true</ShowLabel>
					<HandleReceiveInConnections>false</HandleReceiveInConnections>
					<AgentLinkType>COLLECTION_OF_LINKS</AgentLinkType>
					<AgentLinkBidirectional>true</AgentLinkBidirectional>
					<MessageType>{cdata("Object")}</MessageType>
					<LineStyle>SOLID</LineStyle>
					<LineWidth>1</LineWidth>
					<LineColor>-16777216</LineColor>
					<LineZOrder>UNDER_AGENTS</LineZOrder>
					<LineArrow>NONE</LineArrow>
					<LineArrowPosition>END</LineArrowPosition>
				</AgentLink>
			</AgentLinks>
			<EmbeddedObjects>
{emb_source}
{emb_select}
{emb_q1}
{emb_d1}
{emb_q2}
{emb_d2}
{emb_q3}
{emb_d3}
{emb_sink}
			</EmbeddedObjects>
			<Presentation>
				<Level>
					<Id>{main_level_id}</Id>
					<Name>{cdata("level")}</Name>
					<X>0</X><Y>0</Y>
					<Label><X>10</X><Y>0</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<Z>0</Z>
					<LevelVisibility>DIM_NON_CURRENT</LevelVisibility>
					<Presentation>
{xml_rect(gen, "headerBg", 0, 0, 1000, 68, -15911076, -15911076, 0)}
{xml_text(gen, "headerTitle", 25, 12, "Simulasi Gerbang Keluar (Tap-Out) — Karcis vs RFID", 18, 1, -1)}
{xml_text(gen, "headerSub", 25, 40, "Sel: - | Skenario: -", 12, 0, -1643792, "getHeaderSubtitle()")}
{xml_rect(gen, "flowPanel", 20, 82, 515, 258, -328966, -3355444, 1)}
{xml_text(gen, "flowTitle", 35, 88, "Diagram Aliran Proses (DES — Join-the-Shortest-Queue)", 12, 1, -13421773)}
{xml_rect(gen, "gatePanel", 555, 82, 425, 258, -328966, -3355444, 1)}
{xml_text(gen, "gateTitle", 568, 88, "Visualisasi 2D Gerbang Keluar (Kendaraan & Palang Pintu)", 12, 1, -13421773)}
{xml_rect(gen, "roadAsphalt", 563, 108, 409, 206, rgb(0x334155), rgb(0x1E293B), 1)}
{xml_line(gen, "curbTop", 564, 112, 407, 0, rgb(0xFACC15), 2, "SOLID")}
{xml_line(gen, "curbBot", 564, 310, 407, 0, rgb(0xFACC15), 2, "SOLID")}
{xml_line(gen, "divider12", 568, 178, 399, 0, -1, 1, "DASHED")}
{xml_line(gen, "divider23", 568, 244, 399, 0, -1, 1, "DASHED")}
{xml_text(gen, "roadLblIn", 570, 114, "MASUK →", 8, 1, rgb(0xCBD5E1))}
{xml_text(gen, "roadLblOut", 926, 114, "EXIT →", 8, 1, rgb(0xCBD5E1))}
						<Network>
							<Id>{gen.next()}</Id>
							<Name>{cdata("gateNetwork")}</Name>
							<X>0</X><Y>0</Y>
							<Label><X>10</X><Y>0</Y></Label>
							<PublicFlag>true</PublicFlag>
							<PresentationFlag>true</PresentationFlag>
							<ShowLabel>false</ShowLabel>
							<DrawMode>SHAPE_DRAW_2D</DrawMode>
							<Presentation>
{xml_path(gen, "pathQueue1", 574, 146, 236)}
{xml_path(gen, "pathQueue2", 574, 212, 236)}
{xml_path(gen, "pathQueue3", 574, 278, 236)}
							</Presentation>
							<Z>0</Z>
						</Network>
{xml_point_node(gen, "nodeGate1", 846, 146)}
{xml_point_node(gen, "nodeGate2", 846, 212)}
{xml_point_node(gen, "nodeGate3", 846, 278)}
{xml_rounded_rect(gen, "island1", 826, 119, 52, 14, 4, rgb(0xCBD5E1), rgb(0x475569), 1)}
{xml_rounded_rect(gen, "booth1", 833, 121, 36, 10, 2, rgb(0xEA580C), rgb(0x1E293B), 1, "getGateBoothColor(0)")}
{xml_oval(gen, "lamp1", 874, 126, 3.5, 3.5, rgb(0x22C55E), rgb(0x0F172A), 1, "getGateLampColor(0)")}
{xml_rect(gen, "post1", 869, 132, 5, 5, rgb(0x0F172A), rgb(0x0F172A), 0)}
{xml_rect(gen, "barrier1", 870, 135, 4, 25, rgb(0x16A34A), rgb(0x0F172A), 1, "getBarrierColor(0)", "getBarrierRotation(0)")}
{xml_text(gen, "laneLbl1", 892, 133, "J1", 9, 1, -1, "getLaneShortLabel(0)")}
{xml_rounded_rect(gen, "island2", 826, 185, 52, 14, 4, rgb(0xCBD5E1), rgb(0x475569), 1)}
{xml_rounded_rect(gen, "booth2", 833, 187, 36, 10, 2, rgb(0xEA580C), rgb(0x1E293B), 1, "getGateBoothColor(1)")}
{xml_oval(gen, "lamp2", 874, 192, 3.5, 3.5, rgb(0x22C55E), rgb(0x0F172A), 1, "getGateLampColor(1)")}
{xml_rect(gen, "post2", 869, 198, 5, 5, rgb(0x0F172A), rgb(0x0F172A), 0)}
{xml_rect(gen, "barrier2", 870, 201, 4, 25, rgb(0x16A34A), rgb(0x0F172A), 1, "getBarrierColor(1)", "getBarrierRotation(1)")}
{xml_text(gen, "laneLbl2", 892, 199, "J2", 9, 1, -1, "getLaneShortLabel(1)")}
{xml_rounded_rect(gen, "island3", 826, 251, 52, 14, 4, rgb(0xCBD5E1), rgb(0x475569), 1)}
{xml_rounded_rect(gen, "booth3", 833, 253, 36, 10, 2, rgb(0x1D4ED8), rgb(0x1E293B), 1, "getGateBoothColor(2)")}
{xml_oval(gen, "lamp3", 874, 258, 3.5, 3.5, rgb(0x22C55E), rgb(0x0F172A), 1, "getGateLampColor(2)")}
{xml_rect(gen, "post3", 869, 264, 5, 5, rgb(0x0F172A), rgb(0x0F172A), 0)}
{xml_rect(gen, "barrier3", 870, 267, 4, 25, rgb(0x16A34A), rgb(0x0F172A), 1, "getBarrierColor(2)", "getBarrierRotation(2)")}
{xml_text(gen, "laneLbl3", 892, 265, "J3", 9, 1, -1, "getLaneShortLabel(2)")}
{xml_text(gen, "gateLegend", 565, 319, "Mobil Biru = RFID   |   Mobil Oranye = Karcis   |   Palang Merah = Proses   |   Hijau = Kosong", 9, 0, rgb(0x334155))}
{xml_rect(gen, "kpiPanel", 680, 355, 300, 270, -328966, -3355444, 1)}
{xml_text(gen, "kpiTitle", 698, 366, "Ringkasan Metrik Performa", 13, 1, -13421773)}
{xml_text(gen, "kpiBody", 698, 398, "Menunggu simulasi...", 12, 0, -14606047, "getLiveSummaryText()")}
						<TimePlot>
							<Id>{gen.next()}</Id>
							<Name>{cdata("queueHistoryPlot")}</Name>
							<X>20</X><Y>355</Y>
							<Label><X>0</X><Y>-10</Y></Label>
							<PublicFlag>true</PublicFlag>
							<PresentationFlag>true</PresentationFlag>
							<ShowLabel>false</ShowLabel>
							<DrawMode>SHAPE_DRAW_2D</DrawMode>
							<AutoUpdate>true</AutoUpdate>
							<RecurrenceProperties>
								<Id>{gen.next()}</Id>
								<OccurrenceAtTime>true</OccurrenceAtTime>
								<OccurrenceDate>1796976000000</OccurrenceDate>
								<OccurrenceTime Class="CodeUnitValue">
									<Code>{cdata("0")}</Code>
									<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
								</OccurrenceTime>
								<RecurrenceCode Class="CodeUnitValue">
									<Code>{cdata("10")}</Code>
									<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
								</RecurrenceCode>
							</RecurrenceProperties>
							<EmbeddedIcon>false</EmbeddedIcon>
							<Width>380</Width>
							<Height>270</Height>
							<BackgroundColor/>
							<BorderColor/>
							<ChartArea>
								<XOffset>45</XOffset>
								<YOffset>25</YOffset>
								<Width>315</Width>
								<Height>180</Height>
								<BackgroundColor>-1</BackgroundColor>
								<BorderColor>-16777216</BorderColor>
								<GridColor>-12566464</GridColor>
							</ChartArea>
							<Legend>
								<Place>SOUTH</Place>
								<TextColor>-16777216</TextColor>
								<Size>35</Size>
							</Legend>
							<Labels>
								<HorLabelsPosition>DEFAULT</HorLabelsPosition>
								<VerLabelsPosition>DEFAULT</VerLabelsPosition>
								<TextColor>-12566464</TextColor>
							</Labels>
							<ShowLegend>true</ShowLegend>
							<TimeWindowsMovementType>MOVEMENT_WITH_TIME</TimeWindowsMovementType>
							<TimeWindowUnits>SECOND</TimeWindowUnits>
							<VerScaleFromExpression>{cdata("0")}</VerScaleFromExpression>
							<VerScaleToExpression>{cdata("10")}</VerScaleToExpression>
							<VerScaleType>AUTO</VerScaleType>
							<DrawLine>true</DrawLine>
							<Interpolation>LINEAR</Interpolation>
							<DatasetExpression>
								<Title>{cdata("Total Antrian (Lq)")}</Title>
								<Id>{gen.next()}</Id>
								<Expression>{cdata("dsLq")}</Expression>
								<Color>-14774017</Color>
								<Expression2>{cdata("getTotalQueueSize()")}</Expression2>
								<Expression2Flag>true</Expression2Flag>
								<PointStyle>NONE</PointStyle>
								<LineWidth>2.0</LineWidth>
							</DatasetExpression>
							<SamplesToKeep>600</SamplesToKeep>
							<TimeWindowExpression>{cdata("3600")}</TimeWindowExpression>
							<FillAreaUnderLine>true</FillAreaUnderLine>
							<LabelFormat>MODEL_TIME_UNITS</LabelFormat>
						</TimePlot>
						<BarChart>
							<Id>{gen.next()}</Id>
							<Name>{cdata("laneQueueBar")}</Name>
							<X>420</X><Y>355</Y>
							<Label><X>0</X><Y>-10</Y></Label>
							<PublicFlag>true</PublicFlag>
							<PresentationFlag>true</PresentationFlag>
							<ShowLabel>false</ShowLabel>
							<DrawMode>SHAPE_DRAW_2D</DrawMode>
							<AutoUpdate>true</AutoUpdate>
							<RecurrenceProperties>
								<Id>{gen.next()}</Id>
								<OccurrenceAtTime>true</OccurrenceAtTime>
								<OccurrenceDate>1796976000000</OccurrenceDate>
								<OccurrenceTime Class="CodeUnitValue">
									<Code>{cdata("0")}</Code>
									<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
								</OccurrenceTime>
								<RecurrenceCode Class="CodeUnitValue">
									<Code>{cdata("2")}</Code>
									<Unit Class="TimeUnits">{cdata("SECOND")}</Unit>
								</RecurrenceCode>
							</RecurrenceProperties>
							<EmbeddedIcon>false</EmbeddedIcon>
							<Width>240</Width>
							<Height>270</Height>
							<BackgroundColor/>
							<BorderColor/>
							<ChartArea>
								<XOffset>40</XOffset>
								<YOffset>25</YOffset>
								<Width>180</Width>
								<Height>175</Height>
								<BackgroundColor>-1</BackgroundColor>
								<BorderColor>-16777216</BorderColor>
								<GridColor>-12566464</GridColor>
							</ChartArea>
							<Legend>
								<Place>SOUTH</Place>
								<TextColor>-16777216</TextColor>
								<Size>45</Size>
							</Legend>
							<Labels>
								<HorLabelsPosition>DEFAULT</HorLabelsPosition>
								<VerLabelsPosition>DEFAULT</VerLabelsPosition>
								<TextColor>-12566464</TextColor>
							</Labels>
							<ShowLegend>true</ShowLegend>
							<DataItem>
								<Id>{gen.next()}</Id>
								<Expression>{cdata("queueLane1.size()")}</Expression>
								<Color>-26624</Color>
								<Title>{cdata("Jalur 1")}</Title>
							</DataItem>
							<DataItem>
								<Id>{gen.next()}</Id>
								<Expression>{cdata("queueLane2.size()")}</Expression>
								<Color>-14774017</Color>
								<Title>{cdata("Jalur 2")}</Title>
							</DataItem>
							<DataItem>
								<Id>{gen.next()}</Id>
								<Expression>{cdata("queueLane3.size()")}</Expression>
								<Color>-13395456</Color>
								<Title>{cdata("Jalur 3")}</Title>
							</DataItem>
							<ScaleFromExpression>{cdata("0")}</ScaleFromExpression>
							<ScaleToExpression>{cdata("5")}</ScaleToExpression>
							<ScaleType>AUTO</ScaleType>
							<Bars>
								<Direction>UP</Direction>
								<RelativeWidth>0.75</RelativeWidth>
							</Bars>
						</BarChart>
					</Presentation>
				</Level>
			</Presentation>
		</ActiveObjectClass>
	</ActiveObjectClasses>
	<DifferentialEquationsMethod>EULER</DifferentialEquationsMethod>
	<MixedEquationsMethod>RK45_NEWTON</MixedEquationsMethod>
	<AlgebraicEquationsMethod>MODIFIED_NEWTON</AlgebraicEquationsMethod>
	<AbsoluteAccuracy>1.0E-5</AbsoluteAccuracy>
	<FixedTimeStep>0.001</FixedTimeStep>
	<RelativeAccuracy>1.0E-5</RelativeAccuracy>
	<TimeAccuracy>1.0E-5</TimeAccuracy>
	<Frame>
		<Width>1000</Width>
		<Height>650</Height>
	</Frame>
	<Database>
		<Logging>false</Logging>
		<AutoExport>false</AutoExport>
		<ShutdownCompact>false</ShutdownCompact>
		<ImportSettings>
		</ImportSettings>
		<ExportSettings>
		</ExportSettings>
	</Database>
	<RunConfiguration ActiveObjectClassId="{main_class_id}">
		<Id>{gen.next()}</Id>
		<Name>{cdata("RunConfiguration")}</Name>
		<MaximumMemory>512</MaximumMemory>
		<ModelTimeProperties>
			<StopOption>{cdata("Never")}</StopOption>
			<InitialDate><![CDATA[1796947200000]]></InitialDate>
			<InitialTime><![CDATA[0.0]]></InitialTime>
			<FinalDate><![CDATA[1796950800000]]></FinalDate>
			<FinalTime><![CDATA[3600.0]]></FinalTime>
		</ModelTimeProperties>
		<AnimationProperties>
			<StopNever>true</StopNever>
			<ExecutionMode>realTimeScaled</ExecutionMode>
			<RealTimeScale>10.0</RealTimeScale>
			<EnableZoomAndPanning>true</EnableZoomAndPanning>
			<EnableDeveloperPanel>false</EnableDeveloperPanel>
			<ShowDeveloperPanelOnStart>false</ShowDeveloperPanelOnStart>
		</AnimationProperties>
		<Inputs>
		</Inputs>
		<Outputs>
		</Outputs>
	</RunConfiguration>
	<Experiments>
		<!--   =========   Simulation Experiment   ========  -->
		<SimulationExperiment ActiveObjectClassId="{main_class_id}">
			<Id>{sim_exp_id}</Id>
			<Name>{cdata("Simulation")}</Name>
			<CommandLineArguments />
			<MaximumMemory>512</MaximumMemory>
			<RandomNumberGenerationType>fixedSeed</RandomNumberGenerationType>
			<CustomGeneratorCode>new Random()</CustomGeneratorCode>
			<SeedValue>20261006</SeedValue>
			<SelectionModeForSimultaneousEvents>LIFO</SelectionModeForSimultaneousEvents>
			<VmArgs />
			<LoadRootFromSnapshot>false</LoadRootFromSnapshot>
			<Variables>
{xml_plain_var(gen, "selCell", "double", "2.0", -200, 120)}
{xml_plain_var(gen, "selScenario", "double", "0.0", -200, 160)}
{xml_plain_var(gen, "selMult", "double", "1.0", -200, 200)}
			</Variables>
			<Presentation>
{xml_rect(gen, "simBanner", 0, 0, 1000, 110, -15911076, -15911076, 0)}
{xml_text(gen, "simTitle", 40, 26, "TapOutModel — Simulasi Interaktif", 26, 1, -1)}
{xml_text(gen, "simSubtitle", 40, 68, "Model DES Gerbang Keluar (Tap-Out) Karcis vs RFID — AnyLogic 8.9.10 PLE", 13, 0, -1643792)}
{xml_text(gen, "lblCell", 50, 150, "Sel Data (hari x sesi):", 13, 1, -16777216)}
{xml_text(gen, "valCell", 410, 150, "Selasa-S3", 13, 1, -14774017, "Main.CELL_NAMES[(int) Math.max(0, Math.min(5, Math.round(selCell)))]")}
				<Control Type="Slider">
					<EmbeddedIcon>false</EmbeddedIcon>
					<Id>{gen.next()}</Id>
					<Name>{cdata("sliderCell")}</Name>
					<X>50</X><Y>178</Y>
					<Label><X>0</X><Y>-10</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<BasicProperties Width="340" Height="30">
						<EmbeddedIcon>false</EmbeddedIcon>
						<Enabled>true</Enabled>
						<EnableExpression>{cdata("getEngine().getState() == Engine.IDLE")}</EnableExpression>
					</BasicProperties>
					<ExtendedProperties>
						<DefaultValueCode>{cdata("2.0")}</DefaultValueCode>
						<Orientation>HORIZONTAL</Orientation>
						<MinValue>{cdata("0")}</MinValue>
						<MaxValue>{cdata("5")}</MaxValue>
						<LinkTo>true</LinkTo>
						<Link>selCell</Link>
					</ExtendedProperties>
				</Control>
{xml_text(gen, "hintCell", 50, 212, "0=Selasa-S1  |  1=Selasa-S2  |  2=Selasa-S3  |  3=Rabu-S1  |  4=Rabu-S2  |  5=Rabu-S3", 11, 0, -8355712)}
{xml_text(gen, "lblScen", 50, 255, "Skenario Gerbang:", 13, 1, -16777216)}
{xml_text(gen, "valScen", 410, 255, "As-Is", 13, 1, -14774017, "Main.SCENARIO_NAMES[(int) Math.max(0, Math.min(2, Math.round(selScenario)))]")}
				<Control Type="Slider">
					<EmbeddedIcon>false</EmbeddedIcon>
					<Id>{gen.next()}</Id>
					<Name>{cdata("sliderScenario")}</Name>
					<X>50</X><Y>283</Y>
					<Label><X>0</X><Y>-10</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<BasicProperties Width="340" Height="30">
						<EmbeddedIcon>false</EmbeddedIcon>
						<Enabled>true</Enabled>
						<EnableExpression>{cdata("getEngine().getState() == Engine.IDLE")}</EnableExpression>
					</BasicProperties>
					<ExtendedProperties>
						<DefaultValueCode>{cdata("0.0")}</DefaultValueCode>
						<Orientation>HORIZONTAL</Orientation>
						<MinValue>{cdata("0")}</MinValue>
						<MaxValue>{cdata("2")}</MaxValue>
						<LinkTo>true</LinkTo>
						<Link>selScenario</Link>
					</ExtendedProperties>
				</Control>
{xml_text(gen, "hintScen", 50, 317, "0=As-Is  |  1=Full RFID (semua jalur RFID)  |  2=Full Karcis (semua jalur Karcis)", 11, 0, -8355712)}
{xml_text(gen, "lblMult", 50, 360, "Pengali Laju Kedatangan:", 13, 1, -16777216)}
{xml_text(gen, "valMult", 410, 360, "1.00x", 13, 1, -14774017, "String.format(java.util.Locale.US, \"%.2fx\", selMult)")}
				<Control Type="Slider">
					<EmbeddedIcon>false</EmbeddedIcon>
					<Id>{gen.next()}</Id>
					<Name>{cdata("sliderMult")}</Name>
					<X>50</X><Y>388</Y>
					<Label><X>0</X><Y>-10</Y></Label>
					<PublicFlag>true</PublicFlag>
					<PresentationFlag>true</PresentationFlag>
					<ShowLabel>false</ShowLabel>
					<DrawMode>SHAPE_DRAW_2D</DrawMode>
					<BasicProperties Width="340" Height="30">
						<EmbeddedIcon>false</EmbeddedIcon>
						<Enabled>true</Enabled>
						<EnableExpression>{cdata("getEngine().getState() == Engine.IDLE")}</EnableExpression>
					</BasicProperties>
					<ExtendedProperties>
						<DefaultValueCode>{cdata("1.0")}</DefaultValueCode>
						<Orientation>HORIZONTAL</Orientation>
						<MinValue>{cdata("0.8")}</MinValue>
						<MaxValue>{cdata("1.6")}</MaxValue>
						<LinkTo>true</LinkTo>
						<Link>selMult</Link>
					</ExtendedProperties>
				</Control>
{xml_text(gen, "simNote", 560, 150, "Catatan Eksperimen:\n• Durasi sesi: 3600 detik (1 jam), lalu\n  sistem dikosongkan (drain) otomatis.\n• Disiplin: FIFO, Join-the-Shortest-Queue.\n• Waktu layanan: Gamma, Inverse Gaussian\n  (Michael-Schucany-Haas), & Empiris dari\n  hasil_simulasi/input_models.json.\n• Seed tetap: 20261006 (reproduktif).\n\nEksperimen Multi-Run:\n• ScenarioComparison (900 run)\n• SensitivityAnalysis (450 run)", 12, 0, -13421773)}
			</Presentation>
			<Parameters>
				<Parameter>
					<ParameterName>{cdata("cellIndex")}</ParameterName>
					<ParameterValue Class="CodeValue">
						<Code>{cdata("(int) Math.round(selCell)")}</Code>
					</ParameterValue>
				</Parameter>
				<Parameter>
					<ParameterName>{cdata("scenarioIndex")}</ParameterName>
					<ParameterValue Class="CodeValue">
						<Code>{cdata("(int) Math.round(selScenario)")}</Code>
					</ParameterValue>
				</Parameter>
				<Parameter>
					<ParameterName>{cdata("rateMultiplier")}</ParameterName>
					<ParameterValue Class="CodeValue">
						<Code>{cdata("selMult")}</Code>
					</ParameterValue>
				</Parameter>
				<Parameter>
					<ParameterName>{cdata("sessionDuration")}</ParameterName>
					<ParameterValue Class="CodeValue">
						<Code>{cdata("3600.0")}</Code>
					</ParameterValue>
				</Parameter>
				<Parameter>
					<ParameterName>{cdata("waitThreshold")}</ParameterName>
					<ParameterValue Class="CodeValue">
						<Code>{cdata("60.0")}</Code>
					</ParameterValue>
				</Parameter>
				<Parameter>
					<ParameterName>{cdata("initialQueue")}</ParameterName>
					<ParameterValue Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</ParameterValue>
				</Parameter>
				<Parameter>
					<ParameterName>{cdata("repIndex")}</ParameterName>
					<ParameterValue Class="CodeValue">
						<Code>{cdata("0")}</Code>
					</ParameterValue>
				</Parameter>
			</Parameters>
			<PresentationProperties>
				<EnableZoomAndPanning>true</EnableZoomAndPanning>
				<ExecutionMode>{cdata("realTimeScaled")}</ExecutionMode>
				<Title>{cdata("TapOutModel : Simulation")}</Title>
				<EnableDeveloperPanel>true</EnableDeveloperPanel>
				<ShowDeveloperPanelOnStart>false</ShowDeveloperPanelOnStart>
				<RealTimeScale>20.0</RealTimeScale>
			</PresentationProperties>
			<ModelTimeProperties>
				<StopOption>{cdata("Never")}</StopOption>
				<InitialDate><![CDATA[1796947200000]]></InitialDate>
				<InitialTime><![CDATA[0.0]]></InitialTime>
				<FinalDate><![CDATA[1796950800000]]></FinalDate>
				<FinalTime><![CDATA[3600.0]]></FinalTime>
			</ModelTimeProperties>
			<BypassInitialScreen>false</BypassInitialScreen>
		</SimulationExperiment>

{scen_comp_xml}

{sens_exp_xml}
	</Experiments>
	<RequiredLibraryReference>
		<LibraryName>{cdata("com.anylogic.libraries.processmodeling")}</LibraryName>
		<VersionMajor>8</VersionMajor>
		<VersionMinor>0</VersionMinor>
		<VersionBuild>5</VersionBuild>
	</RequiredLibraryReference>
	<RequiredLibraryReference>
		<LibraryName>{cdata("com.anylogic.libraries.modules.markup_descriptors")}</LibraryName>
		<VersionMajor>1</VersionMajor>
		<VersionMinor>0</VersionMinor>
		<VersionBuild>0</VersionBuild>
	</RequiredLibraryReference>
</Model>
<ConvertersApplied>
{converters_xml}
</ConvertersApplied>
</AnyLogicWorkspace>
"""
    return alp


def main() -> None:
    cells, models = load_data()
    alp_xml = build_alp(cells, models)
    OUT_ALP.parent.mkdir(parents=True, exist_ok=True)
    OUT_ALP.write_text(alp_xml, encoding="utf-8")
    print(f"Generated {OUT_ALP} ({len(alp_xml):,} bytes)")
    print(f"Cells loaded: {[r['key'] for r in cells]}")


if __name__ == "__main__":
    main()
