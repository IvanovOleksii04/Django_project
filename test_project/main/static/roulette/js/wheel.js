// wheel.js
document.addEventListener('DOMContentLoaded', function() {
    // Оновлений масив опцій з типами для стилізації
    var options = [
        { text: "$100", type: "win" },
        { text: "$10", type: "win" },
        { text: "$25", type: "win" },
        { text: "$250", type: "win" },
        { text: "$30", type: "win" },
        { text: "$1000", type: "win" },
        { text: "$1", type: "win" },
        { text: "$200", type: "win" },
        { text: "$45", type: "win" },
        { text: "$500", type: "win" },
        { text: "$5", type: "win" },
        { text: "$20", type: "win" },
        { text: "Lose", type: "lose" },
        { text: "$1000000", type: "jackpot" },
        { text: "Lose", type: "lose" },
        { text: "$350", type: "win" },
        { text: "$5", type: "win" },
        { text: "$99", type: "win" }
    ];

    var startAngle = 0;
    var arc = Math.PI / (options.length / 2);
    var spinTimeout = null;
    var spinArcStart = 10;
    var spinTime = 0;
    var spinTimeTotal = 0;
    var ctx;
    var isSpinning = false;

    // Ініціалізація
    var spinButton = document.getElementById("spin");
    spinButton.addEventListener("click", spin);
    drawRouletteWheel();

    function byte2Hex(n) {
        var nybHexString = "0123456789ABCDEF";
        return String(nybHexString.substr((n >> 4) & 0x0F,1)) + nybHexString.substr(n & 0x0F,1);
    }

    function RGB2Color(r,g,b) {
        return '#' + byte2Hex(r) + byte2Hex(g) + byte2Hex(b);
    }

    function getColor(item, maxitem) {
        var phase = 0;
        var center = 128;
        var width = 127;
        var frequency = Math.PI*2/maxitem;

        red   = Math.sin(frequency*item+2+phase) * width + center;
        green = Math.sin(frequency*item+0+phase) * width + center;
        blue  = Math.sin(frequency*item+4+phase) * width + center;

        return RGB2Color(red,green,blue);
    }

    function drawRouletteWheel() {
        var canvas = document.getElementById("canvas");
        if (canvas.getContext) {
            var outsideRadius = 200;
            var textRadius = 160;
            var insideRadius = 125;
            var centerRadius = 30;

            ctx = canvas.getContext("2d");
            ctx.clearRect(0,0,500,500);

            ctx.strokeStyle = "#444";
            ctx.lineWidth = 3;

            ctx.font = 'bold 14px Helvetica, Arial';

            for(var i = 0; i < options.length; i++) {
                var angle = startAngle + i * arc;
                ctx.fillStyle = getColor(i, options.length);

                ctx.beginPath();
                ctx.arc(250, 250, outsideRadius, angle, angle + arc, false);
                ctx.arc(250, 250, insideRadius, angle + arc, angle, true);
                ctx.stroke();
                ctx.fill();

                ctx.save();
                ctx.shadowOffsetX = -1;
                ctx.shadowOffsetY = -1;
                ctx.shadowBlur = 2;
                ctx.shadowColor = "rgba(0, 0, 0, 0.5)";
                ctx.fillStyle = "#fff";
                ctx.translate(250 + Math.cos(angle + arc / 2) * textRadius,
                            250 + Math.sin(angle + arc / 2) * textRadius);
                ctx.rotate(angle + arc / 2 + Math.PI / 2);
                var text = options[i].text;
                ctx.fillText(text, -ctx.measureText(text).width / 2, 0);
                ctx.restore();
            }

            // Центральний круг
            ctx.fillStyle = "#2d2d2d";
            ctx.beginPath();
            ctx.arc(250, 250, centerRadius, 0, 2 * Math.PI);
            ctx.fill();
            ctx.strokeStyle = "#ffc107";
            ctx.lineWidth = 3;
            ctx.stroke();

            // Стрілка
            ctx.fillStyle = "#ffc107";
            ctx.beginPath();
            ctx.moveTo(250 - 4, 250 - (outsideRadius + 5));
            ctx.lineTo(250 + 4, 250 - (outsideRadius + 5));
            ctx.lineTo(250 + 4, 250 - (outsideRadius - 5));
            ctx.lineTo(250 + 9, 250 - (outsideRadius - 5));
            ctx.lineTo(250 + 0, 250 - (outsideRadius - 13));
            ctx.lineTo(250 - 9, 250 - (outsideRadius - 5));
            ctx.lineTo(250 - 4, 250 - (outsideRadius - 5));
            ctx.lineTo(250 - 4, 250 - (outsideRadius + 5));
            ctx.fill();
        }
    }

    function spin() {
        if (isSpinning) return;

        isSpinning = true;
        spinButton.disabled = true;
        spinButton.classList.add('loading');
        document.getElementById("result").textContent = "";
        document.getElementById("result").className = "result-display";

        spinAngleStart = Math.random() * 10 + 10;
        spinTime = 0;
        spinTimeTotal = Math.random() * 3 + 4 * 1000;
        rotateWheel();
    }

    function rotateWheel() {
        spinTime += 30;
        if(spinTime >= spinTimeTotal) {
            stopRotateWheel();
            return;
        }
        var spinAngle = spinAngleStart - easeOut(spinTime, 0, spinAngleStart, spinTimeTotal);
        startAngle += (spinAngle * Math.PI / 180);
        drawRouletteWheel();
        spinTimeout = setTimeout(rotateWheel, 30);
    }

    function stopRotateWheel() {
        clearTimeout(spinTimeout);
        var degrees = startAngle * 180 / Math.PI + 90;
        var arcd = arc * 180 / Math.PI;
        var index = Math.floor((360 - degrees % 360) / arcd);
        index %= options.length;

        var result = options[index];
        var resultDisplay = document.getElementById("result");
        resultDisplay.textContent = result.text;
        resultDisplay.className = "result-display " + result.type;

        // Центральний текст
        ctx.save();
        ctx.font = 'bold 22px Helvetica, Arial';
        ctx.fillStyle = result.type === "lose" ? "#f44336" :
                       result.type === "jackpot" ? "#ffc107" : "#4CAF50";
        var text = result.text;
        ctx.fillText(text, 250 - ctx.measureText(text).width / 2, 250 + 8);
        ctx.restore();

        isSpinning = false;
        spinButton.disabled = false;
        spinButton.classList.remove('loading');
    }

    function easeOut(t, b, c, d) {
        var ts = (t/=d)*t;
        var tc = ts*t;
        return b+c*(tc + -3*ts + 3*t);
    }
});