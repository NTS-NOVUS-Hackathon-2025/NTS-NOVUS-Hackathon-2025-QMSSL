document.querySelector('.broadcast-btn').addEventListener('click', () => {
  const announcement = document.querySelector('.policy input[type="text"]').value.trim();
  if (announcement) {
    alert(`Announcement: ${announcement}`);
  } else {
    alert('Please enter an announcement before broadcasting.');
  }
});
