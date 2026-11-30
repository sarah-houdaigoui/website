let flag = 0;
function changer() {
	let balp= document.querySelector("#monPara");
	if (flag == 1) {
		balp.classList.remove("vert");
		balp.classList.add("rouge");
		flag = 0;
	}
	else {
		balp.classList.remove("rouge");
		balp.classList.add("vert");
		flag = 1;
	}
}