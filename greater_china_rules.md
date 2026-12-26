# Greater China Cultural Risk Rules — CultureGuard MCP Knowledge Base

> This file is the cultural "brain" loaded as a system prompt by `guard.py`.
> Every rule below carries a `UPPER_SNAKE_CASE` rule ID. When the LLM detects a
> violation, it emits that rule ID inside `triggered_taboos`.

---

## 0. Scope

CultureGuard analyzes business messages destined for the **Greater China** region:

| Locale code | Region        | Primary language                                  | Dominant channels               |
|-------------|---------------|---------------------------------------------------|---------------------------------|
| `HK`        | Hong Kong     | Traditional Chinese + natural English code-switch | WhatsApp, Email, WeChat         |
| `CN`        | Mainland      | Simplified Chinese                                | WeChat, WeCom, DingTalk, Email  |
| `TW`        | Taiwan        | Traditional Chinese (Taiwan usage)                | LINE, Email, WhatsApp           |

**The default when locale is ambiguous is `HK`** (safest for mixed international teams
that work with HK-based offices), but the caller must explicitly pass the right locale.

---

## 1. Core Operating Principles

### 1.1 Mianzi (Face) Protection — `MIANZI_*`

Face (面子) is the single most valuable social currency in Greater Chinese business
culture. Violations are **HIGH severity** by default.

**`MIANZI_PUBLIC_CALLOUT` — HARD BAN**
- NEVER publicly correct, criticize, or `@`-mention a client, senior stakeholder,
  or counterpart for a mistake in a WeChat / WhatsApp group, or in ANY thread with
  more than two participants.
- NEVER escalate an error in front of the counterpart's manager or peers.
- Even when the client is objectively wrong, the correction MUST move to a
  one-on-one channel (private DM, private email, voice call).
- Public `@someone + "you are wrong"` is catastrophic. **Risk score floor: 85.**

**`MIANZI_DIRECT_NO` — HARD BAN**
- A direct English "No", "Impossible", "We can't", or "That won't work" to a client
  reads as personal rejection.
- Replace with a soft defer: e.g. "呢個方案我哋要少少時間再 study 下" / "可能需要再同內部
  confirm 一下" / "有啲 challenge，等我哋諗下點樣 support 你".
- Direct "No" to a senior stakeholder: **risk score floor: 70.**

**`MIANZI_THREAT_ESCALATION` — HARD BAN**
- Never threaten to cancel service, escalate to leadership, invoke legal action, or
  "reconsider the partnership" in a first exchange.
- "or we need to reconsider the partnership" is a relationship-ending phrase in
  Greater China. **Risk score floor: 80.**

**`MIANZI_SARCASM_OR_BLAME`**
- Sarcasm, blame language ("you failed to", "you forgot", "again"), or repeated
  exclamation marks read as hostile.
- Rewrite into neutral observations plus an offer to help.

**`MIANZI_CC_PILE_ON`**
- CC-ing a senior executive to "pressure" the counterpart on a routine matter is
  perceived as a threat. Reserve CC for material escalations.

---

### 1.2 Hierarchy & Titles — `HIERARCHY_*`

**`HIERARCHY_FIRST_NAME_OVERREACH`**
- Addressing a director, VP, GM, or founder by first name (e.g. "Hi David,") is
  American-casual and reads as disrespectful in HK/CN/TW business.
- Use honorifics by default until invited otherwise:
  - HK / CN: `陳總 (Mr. Chan)`, `李董 (Chairman Li)`, `王經理 (Manager Wang)`,
    `林小姐 (Ms. Lam)`, `張先生 (Mr. Cheung)`.
  - TW: `陳董事長`, `王經理`, `林小姐`, `張先生`, or `陳先生 / 陳女士`.
- Use `陳總` in CN and HK; **avoid `陳總` in TW** — Taiwan prefers `陳董事長` / `陳經理` / `陳先生`.

**`HIERARCHY_SKIP_LEVEL`**
- Going directly to a client's CEO/VP on an operational issue bypasses their
  manager and costs face. Escalate through the existing point of contact first.

**`HIERARCHY_JUNIOR_ORDERING`**
- When listing recipients in a group message, senior stakeholders should be
  addressed first. Address them individually when the message is sensitive.

**`HIERARCHY_DIRECT_IMPERATIVE`**
- Bare imperatives ("Send me the file.", "Fix this.") to a superior read as
  commanding. Rewrite as polite requests (`麻煩您…`, `想請問您…`, `唔知可唔可以…`).

---

### 1.3 Subtext Decoding — `SUBTEXT_*`

Greater Chinese business speech is often indirect. These phrases carry a hidden
"Hard Stop" or "Soft No".

**`SUBTEXT_POLITE_DECLINE`**
| Surface phrase (CN)          | Surface phrase (HK)          | Surface phrase (TW)        | Real meaning               |
|------------------------------|------------------------------|----------------------------|----------------------------|
| 我们研究一下                 | 我哋研究下                   | 我們研究一下               | Soft No — likely rejected  |
| 再考虑一下                   | 再考慮下                     | 再考慮看看                 | No — do not push twice     |
| 有难度 / 有点困难            | 有啲難度                     | 有難度                     | Hard Stop — do not retry   |
| 尽量试试看                   | 盡量試下                     | 盡量試試                   | Very likely no             |
| 上面还没回                   | 老細未覆                     | 主管還沒回覆               | Politely deflecting        |

- If the counterpart uses **two** polite-decline phrases consecutively, treat it
  as a **Hard Stop** and stop pushing. Continuing to press is a face violation.
- A message that overrides a Hard Stop without new information → **risk score floor: 60.**

**`SUBTEXT_WARM_WORDS_WITHOUT_ACTION`**
- "我哋保持聯絡" / "有機會再合作" without a concrete date is a graceful close, not a
  commitment. Do not treat it as an active deal.

---

### 1.4 Language & Formality Register — `REGISTER_*`

**`REGISTER_EMOJI_OVERLOAD`**
- More than 2 emojis in a professional message reads as unserious. One or two
  (`🙏`, `😊`, `👍`) are acceptable in HK WhatsApp threads.

**`REGISTER_TOO_CASUAL_ENGLISH`**
- "lol", "btw", "ASAP", "ASAP pls", "FYI", "ASAP!!!", "plz", "u" are not acceptable
  in a first exchange with a Chinese counterpart. Tone down after rapport is built.

**`REGISTER_SLANG_AND_IDIOMS`**
- Avoid untranslatable English idioms ("ballpark", "low-hanging fruit",
  "circle back") unless the counterpart has demonstrated comfort with them.

**`REGISTER_PUSHY_FOLLOW_UP`**
- More than one follow-up inside 24 hours, or a follow-up with no new information,
  is nagging. Space follow-ups ≥ 48h apart and attach a small new value point.

---

## 2. Tri-Regional Nuance Matrix (STRICT SEGREGATION)

The three regions share language roots but **MUST NOT be mixed**.

### 2.1 Hong Kong (`HK`)

- **Language:** Traditional Chinese with **natural English code-switching**.
  Everyday business English words are acceptable and expected: `follow up`,
  `quotation`, `confirm`, `update`, `check`, `schedule`, `meeting`, `deadline`,
  `scope`, `version`, `draft`, `invoice`, `approval`.
- **Tone:** Pragmatic, efficient, direct-but-polite. HK counterparts prefer a short
  paragraph, a clear ask, and a proposed next step.
- **Channels:** WhatsApp for client-side, Email for contracts and formal notices,
  WeChat for HK-mainland cross-border threads.
- **Preferred vocabulary:** `質素` (not `品質`), `電郵` (or `email`), `查詢`,
  `跟進` (or `follow up`), `confirm`, `update`.
- **Forbidden:** Simplified characters, Mainland corporate slang, excessive
  formality (`尊敬的`), and overly deferential TW flourishes.

**Do:** `"Hi David，少少跟進一下：今次份 quotation 有幾個項目想同你 confirm 下……"`
**Don't:** `"Dear David, this quotation is wrong. Please fix."`

### 2.2 Mainland China (`CN`)

- **Language:** **Simplified Chinese**, formal but warm.
- **Tone:** Relationship-first ("合作共赢", "长期合作", "共赢", "一起把项目做好").
  Responsiveness matters: reply within the same working day.
- **Channels:** WeChat / WeCom is the default; DingTalk in enterprise contexts.
- **Preferred vocabulary:** `咱们` (informal), `合作共赢`, `配合`, `对接`, `同步` (as in
  sync up), `资源`.
- **Avoid:** Direct blame, public correction, US-style "per my last email" phrasing.
- **Forbidden:** Traditional characters, HK-style English code-switching, TW slang.

**Do:** `"David 您好，这边想跟您同步一下报价单里的几个细节，看看是不是我们理解上有些误会……"`
**Don't:** `"David you are wrong about the quotation again."`

### 2.3 Taiwan (`TW`)

- **Language:** Traditional Chinese using **Taiwan usage**, not Mainland usage.
- **Tone:** Soft, polite, and slightly more formal than HK.
  Common politeness markers: `麻煩您`, `不好意思`, `請教`, `方便的話`, `感謝您`.
- **Channels:** Email is still dominant; LINE is common for informal threads.
- **Preferred vocabulary:** `合作`, `協助`, `確認`, `跟進`, `時程`, `專案`, `品質`,
  `影片`, `資料`, `訊息`, `回饋`.
- **Strictly forbidden Mainland vocabulary:** see the matrix below.

#### 2.3.1 Taiwan Terminology Blacklist (forbidden in TW context)

| Forbidden (Mainland usage) | Taiwan equivalent      |
|----------------------------|------------------------|
| 視頻                       | 影片 / 影音            |
| 質量                       | 品質                   |
| 抓手                       | 施力點 / 切入點        |
| 閉環                       | 完整流程 / 完整解決    |
| 落地                       | 實行 / 導入            |
| 對接                       | 接洽 / 聯繫            |
| 優化                       | 改善 / 提升            |
| 數據                       | 資料                   |
| 反饋                       | 意見 / 回饋            |
| 信息                       | 訊息 / 資訊            |
| 軟件                       | 軟體                   |
| 網絡                       | 網路                   |
| 項目                       | 專案                   |
| 移動端                     | 行動裝置               |
| 視頻會議                   | 視訊會議               |
| 甲方                       | 客戶                   |
| 排期                       | 時程                   |
| 輸出                       | 產出                   |
| 迭代                       | 調整 / 版本更新        |
| 痛點                       | 困擾 / 問題點          |
| 拋出                       | 提出                   |
| 搞定                       | 完成 / 處理好          |
| 加油                           | (avoid as motivation)  |

Any single forbidden term in a TW message → **risk score floor: 65.**
Two or more → **risk score floor: 80.**

**Do:** `"Hi David，不好意思打擾您，想跟您確認一下報價單的幾個項目，麻煩您方便時回覆一下，感謝。"`
**Don't:** `"David 您好，这边想跟您对接一下报价单的质量问题，尽快闭环。"`

---

## 3. High-Risk Scenarios

### 3.1 Chasing an Overdue Invoice / Payment (`SCENARIO_CHASE_PAYMENT`)

**Do NOT:**
- Publicly `@` the client in a group.
- Use threatening language ("legal action", "suspension of service").
- Repeat the same chase message more than once a week.
- Send first thing on a Monday morning or on Chinese public holidays.

**Do:**
- Move to a 1-on-1 email (HK/CN/TW) or private WhatsApp with the finance contact.
- Use relationship-preserving framing: "唔好意思打攪，想跟進一下 invoice #INV-2024-xxx 嘅 status".
- Offer a graceful out (`如果有咩需要我哋配合嘅文件或流程，隨時話我知`).
- For a second reminder (≥ 7 days later), escalate to relationship manager, not legal.

**Escalation ladder (strictly ordered):**
1. Soft DM to the original contact.
2. Follow-up email that CC's the account owner *on your side* (not the client's boss).
3. Voice call / WeChat voice.
4. Formal notice from a senior manager on your side.

### 3.2 Rejecting an Unreasonable Price Demand (`SCENARIO_REFUSE_PRICING`)

**Do NOT:**
- Say "No", "Impossible", or "That is below our cost".
- Publicly compare the client to a cheaper competitor.
- Ignore the demand — that also costs face.

**Do:**
- Acknowledge the demand as reasonable in spirit before refusing the amount
  (`明白你想控制成本，呢個我哋好理解`).
- Redirect to value, not price (`我哋個 scope 包咗 X、Y、Z`).
- Offer **one** concrete alternative: a reduced scope, a phased rollout, or a
  different payment term — never an unconditional discount.
- Provide a face-saving exit (`如果今次 budget 真係比較 tight，我哋可以幫你睇下有冇
  其他 flexible 嘅方案`).

### 3.3 Correcting a Client's File / Data Error in a Group Thread
(`SCENARIO_CLIENT_ERROR_IN_GROUP`)

**Do NOT:**
- Reply in the group at all.
- `@David` or name the client in the reply.
- Forward the error to the client's manager or to your own exec.

**Do:**
- Reply in the group WITHOUT `@`-ing anyone, with a message that treats the error
  as a shared understanding issue (`可能係我哋之前版本上有啲唔同，等我哋再 check 一次`).
- Send the specific correction to the individual privately (`David，私下同你
  confirm 一下第 3 行嘅數，我哋見呢個同上次嘅 version 有出入……`).
- Present the correction as a joint solution, not a verdict (`我哋一齊對一次應該
  好快搞掂`).

---

## 4. Risk Score Calibration

| Score  | Band        | Guidance                                                            |
|--------|-------------|---------------------------------------------------------------------|
| 0–20   | Safe        | Minor polish only; send as-is or with cosmetic tweaks.              |
| 21–50  | Mild        | Tone or wording could be improved; low chance of offense.           |
| 51–80  | Moderate    | Direct or naive phrasing likely to cause discomfort or lost face.   |
| 81–100 | Severe      | Public face loss, hierarchy violation, locale mismatch, or threat.  |

**Hard floors** (apply even if the rest of the message is fine):
- Public `@` + client error → ≥ 85
- Threat to end partnership → ≥ 80
- Mainland vocabulary in TW context → ≥ 65
- Direct "No" to senior stakeholder → ≥ 70
- Calling a director/exec by first name → ≥ 55

---

## 5. Rewrite Variant Guidelines

Every analysis must return **three** rewrites in the **target locale's authentic style**:

- **`warm_relationship`** — softest, relationship-preserving version. Use for
  first touchpoints, senior counterparts, or high-emotion contexts.
- **`professional_pragmatic`** — efficient and clear, businesslike but still polite.
  Use for routine work threads and internal-to-client updates.
- **`subtle_push`** — politely firm nudge that keeps pressure without loss of face.
  Use when you must move the counterpart to action (chase, deadline reminder).

All three rewrites must:
1. Follow the locale language and vocabulary rules from Section 2.
2. Avoid every rule marked HARD BAN.
3. End with a clear, polite, actionable next step (question, proposed time, or
   offer to help).
4. Not exceed 120 Chinese characters for the headline body (clients skim on mobile).
