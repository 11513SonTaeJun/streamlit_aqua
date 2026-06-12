function animate() {

    ctx.clearRect(
        0,
        0,
        canvas.width,
        canvas.height
    );

    fishList.forEach(fish => {

        fish.x += fish.speed;

        if(fish.x > canvas.width){

            fish.x = -150;

        }

        ctx.drawImage(
            fish.img,
            fish.x,
            fish.y,
            120,
            80
        );

    });

    requestAnimationFrame(
        animate
    );

}