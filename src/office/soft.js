/** 번지는 빛을 작은 종이에 미리 그려 둔다. 화면에 바로 그리면 그래픽 카드가 처음 그리는 빛마다 준비를 하느라 0.3초쯤 멈춘다.
    willReadFrequently는 이 종이를 그래픽 카드가 아니라 CPU가 그리게 한다. 화면에는 다 된 그림을 얹기만 한다 */
export function soft(w, h, paint, z = 2) {
  const c = document.createElement("canvas"), q = c.getContext("2d", { willReadFrequently: true });
  c.width = Math.ceil(w * z); c.height = Math.ceil(h * z); q.scale(z, z); paint(q);
  return c;
}
