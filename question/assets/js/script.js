(function () {
    "use strict";

    window.dataLayer = window.dataLayer || [];
    // =========================
    //  設定（必要に応じて変更）
    // =========================
    var NEXT_URL = "https://l.salons.jp/reservations/create?shopId=9f9d6fe1-f322-4a07-8e58-96545ea62701&menuId=RSV0017";
    var REDIRECT_AFTER_MS = 15000;
    var VIDEOS = [
        "./assets/video/bg1.mp4",
        "./assets/video/bg2.mp4",
        "./assets/video/bg3.mp4",
        "./assets/video/bg4.mp4",
    ];

    var FINAL_IMAGE = "./assets/img/last-image.png";
    // ===== 追加：動画プール＆使い回し =====
    const pool = new Map(); // url -> hidden video element

    function warmUpVideos(urls) {
        urls.forEach((url) => {
            if (pool.has(url)) return;
            const v = document.createElement("video");
            v.preload = "auto";
            v.muted = true;
            v.playsInline = true;
            v.setAttribute("playsinline", "");
            v.setAttribute("webkit-playsinline", "");
            v.setAttribute("muted", "");
            v.src = url;
            v.style.display = "none";
            document.body.appendChild(v); // 画面外で温める
            try {
                v.load();
            } catch (_) { }
            pool.set(url, v);
        });
    }
    function showVideo(url, bgEl, posterUrl) {
        // mainVideo要素を取得し、src/posterのみ切り替え
        const v = document.getElementById("mainVideo");
        const posterImg = document.querySelector("#bg img");
        if (posterImg) {
            if (posterUrl) posterImg.src = posterUrl;
            posterImg.style.opacity = 1; // ← 重要：次のステップで再び見せる
        }
        if (!v) return;
        if (posterUrl) v.poster = posterUrl;
        else v.removeAttribute("poster");

        // プール済みがあれば同じURLを即差し替え
        const warmed = pool.get(url);
        // 同じURLなら load() しない
        const nextSrc = (pool.get(url)?.currentSrc || pool.get(url)?.src || url);
        if (v.getAttribute('src') !== nextSrc) {
            v.src = nextSrc;
            v.load();
        }
        v.addEventListener(
            "canplay",
            () => {
                v.play().catch(() => { });
                v.style.opacity = "1";
                // 実フレーム描画後にフェード
                onFirstFrame(v, () => { if (posterImg) posterImg.style.opacity = 0; });
            },
            { once: true }
        );

        // 次の 1 本を先読み
        const idx = VIDEOS.indexOf(url);
        const next = idx + 1;
        if (next < VIDEOS.length) {
            const nextUrl = VIDEOS[next];
            if (!pool.has(nextUrl)) {
                const pre = document.createElement("video");
                pre.preload = "auto";
                pre.muted = true;
                pre.playsInline = true;
                pre.setAttribute("playsinline", "");
                pre.setAttribute("muted", "");
                pre.src = nextUrl;
                pre.style.display = "none";
                document.body.appendChild(pre);
                try {
                    pre.load();
                } catch (_) { }
                pool.set(nextUrl, pre);
            }
        }
    }

    function switchVideo(url, posterUrl) {
        const video = document.getElementById("mainVideo");
        if (!video) return;
        video.style.opacity = "0";
        if (posterUrl) video.poster = posterUrl;
        else video.removeAttribute("poster");
        video.src = url;
        video.load();
        video.addEventListener(
            "canplay",
            () => {
                video.play().catch(() => { });
                video.style.opacity = "1";
            },
            { once: true }
        );
    }

    // =========================
    //  DOM 準備
    // =========================
    document.addEventListener("DOMContentLoaded", function () {
        warmUpVideos(VIDEOS);

        // =========================
        //  LP：5ステップ進行ロジック
        // =========================
        (function () {
            // 必須要素の取得
            var segs = Array.prototype.slice.call(document.querySelectorAll(".seg"));
            var bg = document.getElementById("bg");
            var qCard = document.getElementById("qCard");
            var qTitle = document.getElementById("qTitle");
            var qChoices = document.getElementById("qChoices");
            var cta = document.getElementById("cta");
            var ctaBtn = document.getElementById("ctaBtn");
            var ovl = document.getElementById("ovl");
            var prevBtn = document.getElementById("prevBtn");
            var nextBtn = document.getElementById("nextBtn");
            var promo = document.querySelector(".campaign");
            var stage = document.querySelector(".stage");

            // 要素が足りない場合は処理しない（他ページ共通JSでも安全）
            if (!segs.length || !bg || !qCard || !cta) return;

            // デバッグ：本数チェック
            if (segs.length !== 5) {
                console.error(
                    "ステップバー（.seg）は5本である必要があります。現在:",
                    segs.length
                );
            }

            var STEPS = [
                {   // アンケート1問目
                    name: "interest",
                    title: "整体に\n興味がありますか？",
                    options: [
                        ["行ったことがなく興味あり", "interested"],
                        ["通ったことがあり興味あり", "somewhat_interested"],
                        ["通っていたが興味なし", "not_much"],
                        ["行ったこともなく興味なし", "not_at_all"],
                    ],
                },
                {   // アンケート2問目
                    name: "experience",
                    title: "身体のために\nしていることはありますか？",
                    options: [
                        ["運動", "never"],
                        ["ピラティス・ヨガ", "once"],
                        ["ジム・筋トレ", "few_times"],
                        ["あまりやっていない", "regularly"],
                    ],
                },
                {   // アンケート3問目
                    name: "effect",
                    title: "美容整体に\n求める変化は？",
                    options: [
                        ["小顔や肩甲骨見せ等の美容面", "skin_condition"],
                        ["代謝改善によるダイエット効果", "relax_stress"],
                        ["肩こりや腰痛の緩和", "face_lift"],
                        ["姿勢の改善", "other"],
                    ],
                },
                {   // アンケート4問目
                    name: "important",
                    title: "整体で\n重視する点は？",
                    options: [
                        ["料金", "price"],
                        ["効果", "effect"],
                        ["スタッフとの相性", "atmosphere"],
                        ["立地的な通いやすさ", "location"],
                    ],
                },
                { name: "final" }, // 5枚目（CTA）
            ];

            var answers = new Map();
            var stepIndex = 0;
            var timer = null;
            var startedAt = 0;

            function mountStep(i) {
                stepIndex = Math.max(0, Math.min(4, i));
                updateStepbar();
                clearInterval(timer);
                startedAt = Date.now();

                if (promo) promo.style.display = stepIndex === 4 ? "none" : "";
                if (stage) {
                    stage.classList.toggle("no-before", stepIndex === 4);
                }

                const mainVideo = document.getElementById("mainVideo");
                if (stepIndex < 4) {
                    // poster画像を動画ごとに切り替えたい場合はここで指定
                    let posterUrl = `./assets/video/bg${stepIndex + 1}-thumb.webp`;
                    showVideo(VIDEOS[stepIndex], bg, posterUrl);
                    if (mainVideo) mainVideo.style.display = "";
                    // imgが残っていたら消す
                    // const img = bg.querySelector("img");
                    // if (img) img.remove();
                } else {
                    // 5枚目は画像表示
                    if (mainVideo) mainVideo.style.display = "none";
                    let img = bg.querySelector("img");
                    if (!img) {
                        img = document.createElement("img");
                        bg.appendChild(img);
                    }
                    img.src = FINAL_IMAGE;
                    img.alt = "";
                    img.loading = "eager";
                    img.decoding = "async";
                }

                // カード or CTA
                if (stepIndex < 4) {
                    qCard.hidden = false;
                    cta.hidden = true;
                    var step = STEPS[stepIndex];
                    // qTitle.textContent = step.title;
                    qTitle.innerHTML = step.title.replace(/\n/g, "<br>");
                    qChoices.innerHTML = "";
                    step.options.forEach(function (pair) {
                        var label = pair[0],
                            val = pair[1];
                        var btn = document.createElement("button");
                        btn.type = "button";
                        btn.innerHTML = label.replace(/\n/g, "<br>");
                        btn.addEventListener("click", function () {
                            answers.set(step.name, val);
                            // 回答をGTMへ飛ばす
                            window.dataLayer.push({
                                event: "lp_answer",
                                step: step.name,         
                                stepIndex: stepIndex,              
                                answer_label: label,                 
                                answer_value: val                      
                            });
                            next("answered");
                        });
                        qChoices.appendChild(btn);
                    });
                    timer = setInterval(tick, 100);
                } else {
                    // 5枚目：15秒かけてバーを満たすが自動遷移はしない
                    qCard.hidden = true;
                    cta.hidden = false;
                    timer = setInterval(tick, 100);
                }

                if (prevBtn) prevBtn.classList.toggle("is-hidden", stepIndex === 0); // 1枚目は前へ隠す
                if (nextBtn) nextBtn.classList.toggle("is-hidden", stepIndex === 4); // 最後は次へ隠す
            }

            function updateStepbar() {
                segs.forEach(function (seg, idx) {
                    var fill = seg.querySelector("i");
                    if (!fill) return;
                    if (idx < stepIndex) {
                        fill.style.width = "100%";
                        seg.classList.remove("active");
                    } else if (idx === stepIndex) {
                        fill.style.width = "0%";
                        seg.classList.add("active");
                    } else {
                        fill.style.width = "0%";
                        seg.classList.remove("active");
                    }
                });
            }

            function tick() {
                var elapsed = Date.now() - startedAt;
                var remain = Math.max(REDIRECT_AFTER_MS - elapsed, 0);
                var p = Math.min(elapsed / REDIRECT_AFTER_MS, 1);

                var seg = segs[stepIndex];
                if (!seg) return;
                var activeFill = seg.querySelector("i");
                if (!activeFill) return;

                activeFill.style.width = (p * 100).toFixed(2) + "%";

                if (remain === 0) {
                    clearInterval(timer);
                    // 1〜4枚目は自動で次へ、5枚目は遷移しない
                    if (stepIndex < 4) next("timeout");
                }
            }

            function next(reason) {
                clearInterval(timer);
                if (stepIndex < 4) {
                    var fill = segs[stepIndex] && segs[stepIndex].querySelector("i");
                    if (fill) fill.style.width = "100%";
                    mountStep(stepIndex + 1);
                }
            }

            function prev() {
                clearInterval(timer);
                if (stepIndex > 0) mountStep(stepIndex - 1);
            }

            function goNext(reason) {
                if (ovl) ovl.classList.add("show");
                const params = new URLSearchParams();
                answers.forEach((v, k) => {
                    params.set(k, v);
                });
                params.set("_tr", reason);

                const url =
                    NEXT_URL + (params.toString() ? "&" + params.toString() : "");
                window.location.href = url; // ← 直接ジャンプ

            }

            // イベント
            if (ctaBtn)
                ctaBtn.addEventListener("click", function () {
                    goNext("cta");
                });
            if (prevBtn) prevBtn.addEventListener("click", prev);
            if (nextBtn)
                nextBtn.addEventListener("click", () => {
                    if (stepIndex < 4) next("nav");
                });

            // 初期化
            mountStep(0);
        })();
    });

    // 375x645基準で“中身を丸ごと”枠にフィットさせる
    document.addEventListener("DOMContentLoaded", () => {
        const phone = document.querySelector(".phone");
        const canvas = document.querySelector(".canvas");
        if (!phone || !canvas) return;

        const BASE_W = 375,
            BASE_H = 645;

        const fit = () => {
            const w = phone.clientWidth;
            const h = phone.clientHeight;
            const s = Math.min(w / BASE_W, h / BASE_H);
            canvas.style.transform = `scale(${s})`;
        };

        new ResizeObserver(fit).observe(phone);
        fit();
    });
})();