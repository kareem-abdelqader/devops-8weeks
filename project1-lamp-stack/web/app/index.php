<?php
$config = require '/var/www/app_config/config.php';
$dsn = "mysql:host={$config['host']};dbname={$config['dbname']};charset=utf8mb4";
$pdo = new PDO($dsn, $config['user'], $config['pass']);

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $action = $_POST['action'] ?? '';                         // NEW

    if ($action === 'add') {                                   // NEW
        $name = trim($_POST['name'] ?? '');
        $role = trim($_POST['role'] ?? '');
        if ($name !== '' && $role !== '') {
            $stmt = $pdo->prepare("INSERT INTO employees (name, role) VALUES (?, ?)");
            $stmt->execute([$name, $role]);
        }
    } elseif ($action === 'delete') {                          // NEW
        $id = (int)($_POST['id'] ?? 0);                        // NEW
        if ($id > 0) {                                         // NEW
            $stmt = $pdo->prepare("DELETE FROM employees WHERE id = ?");  // NEW
            $stmt->execute([$id]);                             // NEW
        }                                                      // NEW
    }                                                          // NEW

    header('Location: /');
    exit;
}

$rows = $pdo->query("SELECT * FROM employees")->fetchAll(PDO::FETCH_ASSOC);
?>
<!DOCTYPE html>
<html>
<head><title>Employees</title></head>
<body>
<h1>Employees</h1>
<form method="post">
  <input type="hidden" name="action" value="add">
  <input name="name" placeholder="Name" required>
  <input name="role" placeholder="Role" required>
  <button type="submit">Add</button>
</form>
<table border="1">
  <tr><th>ID</th><th>Name</th><th>Role</th><th>Action</th></tr>  <!-- NEW: Action -->
  <?php foreach ($rows as $row): ?>
  <tr>
    <td><?= htmlspecialchars($row['id']) ?></td>
    <td><?= htmlspecialchars($row['name']) ?></td>
    <td><?= htmlspecialchars($row['role']) ?></td>
    <td>                                                         <!-- NEW -->
      <form method="post">                                       <!-- NEW -->
        <input type="hidden" name="action" value="delete">       <!-- NEW -->
        <input type="hidden" name="id" value="<?= htmlspecialchars($row['id']) ?>">  <!-- NEW -->
        <button type="submit">Delete</button>                    <!-- NEW -->
      </form>                                                    <!-- NEW -->
    </td>                                                        <!-- NEW -->
  </tr>
  <?php endforeach; ?>
</table>
</body>
</html>
