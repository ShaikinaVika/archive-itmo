package pokemons;
import attacks.physical.*;
import attacks.status.*;
import ru.ifmo.se.pokemon.*;
import attacks.special.*;

final public class Luvdisk extends Pokemon {
    public Luvdisk(String name, int level) {
        super(name,level);
        setType(Type.WATER);
        setStats(43,30,55,40,65,97);
        setMove(new DrainingKiss(), new AquaJet(), new Confide(), new Facade());
    }
}
