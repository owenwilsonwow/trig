document.addEventListener('DOMContentLoaded', () => {
    const canvas = document.getElementById('trigCanvas');
    const ctx = canvas.getContext('2d');

    // Hi-DPI support
    const dpr = window.devicePixelRatio || 1;
    const size = 600;
    canvas.width = size * dpr;
    canvas.height = size * dpr;
    canvas.style.width = size + 'px';
    canvas.style.height = size + 'px';
    ctx.scale(dpr, dpr);

    const radius = 200;
    const centerX = size / 2;
    const centerY = size / 2;

    function drawCircle() {
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, 0, 2 * Math.PI);
        ctx.strokeStyle = '#555';
        ctx.lineWidth = 1;
        ctx.stroke();

        // Draw axes through center
        ctx.beginPath();
        ctx.moveTo(centerX - radius - 20, centerY);
        ctx.lineTo(centerX + radius + 20, centerY);
        ctx.moveTo(centerX, centerY - radius - 20);
        ctx.lineTo(centerX, centerY + radius + 20);
        ctx.strokeStyle = '#444';
        ctx.lineWidth = 0.5;
        ctx.stroke();
    }

    function updateValues(sin, cos, degrees, tan) {
        document.getElementById('sinVal').textContent = sin.toFixed(4);
        document.getElementById('cosVal').textContent = cos.toFixed(4);
        document.getElementById('tanVal').textContent = isFinite(tan) ? tan.toFixed(4) : '∞';
        document.getElementById('degVal').textContent = degrees.toFixed(1) + '°';
    }

    canvas.addEventListener('mousemove', function (event) {
        const rect = canvas.getBoundingClientRect();
        const mouseX = event.clientX - rect.left;
        const mouseY = event.clientY - rect.top;

        // Vector from center to mouse (canvas coords: y-down)
        const dx = mouseX - centerX;
        const dy = centerY - mouseY; // flip y so up is positive

        // Angle in standard math convention (CCW from +x axis)
        let angle = Math.atan2(dy, dx);
        if (angle < 0) angle += 2 * Math.PI; // normalize to [0, 2π)

        const sin = Math.sin(angle);
        const cos = Math.cos(angle);
        const tan = Math.tan(angle);

        // Point on the unit circle (canvas coords)
        const px = centerX + radius * cos;
        const py = centerY - radius * sin; // flip y back

        ctx.clearRect(0, 0, size, size);
        drawCircle();

        // --- Radius line (black) ---
        ctx.beginPath();
        ctx.moveTo(centerX, centerY);
        ctx.lineTo(px, py);
        ctx.strokeStyle = '#ccc';
        ctx.lineWidth = 2;
        ctx.stroke();

        // --- Cosine line (blue, horizontal) ---
        ctx.beginPath();
        ctx.moveTo(centerX, centerY);
        ctx.lineTo(px, centerY);
        ctx.strokeStyle = '#4ea8de';
        ctx.lineWidth = 3;
        ctx.stroke();

        // --- Sine line (red, vertical) ---
        ctx.beginPath();
        ctx.moveTo(px, centerY);
        ctx.lineTo(px, py);
        ctx.strokeStyle = '#e05561';
        ctx.lineWidth = 3;
        ctx.stroke();

        // --- Tangent line (green) ---
        // The tangent at the point on the circle intersects the vertical line x = centerX + radius
        // when in Q1/Q4, and x = centerX - radius when in Q2/Q3.
        if (isFinite(tan) && Math.abs(tan) < 50) {
            // Tangent intercept on x = ±radius line
            const tangentY = centerY - radius * tan;
            const tangentX = centerX + radius;

            ctx.beginPath();
            ctx.moveTo(px, py);
            ctx.lineTo(tangentX, tangentY);
            ctx.strokeStyle = '#61c454';
            ctx.lineWidth = 2;
            ctx.stroke();

            // Tangent length indicator line along x-axis
            ctx.beginPath();
            ctx.moveTo(px, centerY);
            ctx.lineTo(tangentX, centerY);
            ctx.strokeStyle = '#61c454';
            ctx.lineWidth = 1;
            ctx.setLineDash([4, 4]);
            ctx.stroke();
            ctx.setLineDash([]);
        }

        // --- Angle arc ---
        ctx.beginPath();
        // Canvas arc goes clockwise, our angle is CCW, so we draw from 0 to -angle clockwise
        ctx.arc(centerX, centerY, 35, 0, -angle, true);
        ctx.strokeStyle = '#f0c040';
        ctx.lineWidth = 2;
        ctx.stroke();

        // --- Labels ---
        ctx.font = '13px Inter, sans-serif';
        ctx.fillStyle = '#f0c040';
        const labelAngle = angle / 2;
        ctx.fillText('θ', centerX + 42 * Math.cos(labelAngle) - 4, centerY - 42 * Math.sin(labelAngle) + 4);

        ctx.fillStyle = '#e05561';
        ctx.fillText('sin', px + 6, centerY + (py - centerY) / 2 + 4);

        ctx.fillStyle = '#4ea8de';
        ctx.fillText('cos', centerX + (px - centerX) / 2 - 10, centerY + 18);

        if (isFinite(tan) && Math.abs(tan) < 50) {
            ctx.fillStyle = '#61c454';
            ctx.fillText('tan', centerX + radius + 4, centerY - radius * tan / 2 + 4);
        }

        // --- Point on circle ---
        ctx.beginPath();
        ctx.arc(px, py, 5, 0, 2 * Math.PI);
        ctx.fillStyle = '#fff';
        ctx.fill();
        ctx.strokeStyle = '#ccc';
        ctx.lineWidth = 1.5;
        ctx.stroke();

        updateValues(sin, cos, angle * (180 / Math.PI), tan);
    });

    drawCircle();
    updateValues(0, 1, 0, 0);
});
