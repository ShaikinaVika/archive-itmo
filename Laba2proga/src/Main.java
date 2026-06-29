import pokemons.*;
import ru.ifmo.se.pokemon.*;
public class Main {
    public static void main(String[] args) {
        Battle b = new Battle();
        Helioptile p1 = new Helioptile("В главных ролях", 1);
        Heliolisk p2 = new Heliolisk("Злодей британец", 1);
        Luvdisk p3 = new Luvdisk("Так себе шутник", 1);
        Poliwrath p4 = new Poliwrath("Пубертатная язва", 1);
        Poliwhirl p5 = new Poliwhirl("Какой-то мужик", 1);
        Poliwag p6 = new Poliwag("Недопонятый гений", 1);
        b.addAlly(p1);
        b.addAlly(p2);
        b.addAlly(p3);
        b.addFoe(p4);
        b.addFoe(p5);
        b.addFoe(p6);
        b.go();
    }
}

