package com.medicore.opd;
import org.springframework.boot.*;
import org.springframework.boot.autoconfigure.*;
import org.springframework.web.bind.annotation.*;
import org.springframework.jdbc.core.JdbcTemplate;
import java.util.*;
@SpringBootApplication
@RestController
@RequestMapping("/api/opd")
public class OpdApplication {
  private final JdbcTemplate db;
  public OpdApplication(JdbcTemplate db){ this.db=db;
    db.execute("CREATE TABLE IF NOT EXISTS opd_visits(id SERIAL PRIMARY KEY, patient_name TEXT, doctor TEXT, complaint TEXT, visit_date TIMESTAMP DEFAULT now())");
  }
  public static void main(String[] a){ SpringApplication.run(OpdApplication.class,a); }
  @GetMapping public Map<String,Object> list(){
    var rows=db.queryForList("SELECT * FROM opd_visits ORDER BY id");
    return Map.of("module","OPD","technology","Java Spring Boot","database","PostgreSQL","count",rows.size(),"data",rows);
  }
  @PostMapping public Map<String,Object> add(@RequestBody Map<String,String> b){
    db.update("INSERT INTO opd_visits(patient_name,doctor,complaint) VALUES(?,?,?)",b.get("patient_name"),b.get("doctor"),b.get("complaint"));
    return Map.of("status","created");
  }
}
