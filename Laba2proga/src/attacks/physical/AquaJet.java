package attacks.physical;
import ru.ifmo.se.pokemon.*;

final public class AquaJet extends PhysicalMove {
    public AquaJet(){

        super(Type.WATER,40,100,1,1);
    }
    protected String describe(){
        return "использует Aqua Jet и наносит урон";
    }
}
